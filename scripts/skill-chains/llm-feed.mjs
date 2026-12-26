/**
 * LLM feed layer: generates the candidates / questions / rubrics / compressed state
 * that Jev consumes. Default implementation is deterministic (no network) so CI and
 * agents without keys stay reproducible. Inject `generate` for a live cheap LLM.
 *
 * High-end models must NOT be used here (enforced via model-router).
 */
import { assertModelPolicy, routeModel } from "./model-router.mjs";
import { neighborsAsChoiceCriteria } from "./branching-graph.mjs";
import { fingerprint } from "./hash.mjs";
import { noveltyQuestionPack } from "./novelty-steer.mjs";

/**
 * @typedef {object} FeedContext
 * @property {string} intent user intent / brief snippet
 * @property {string} [innovation] what is novel about this game
 * @property {string} [focus] current focus axis
 * @property {object} [brief] optional game-brief fields
 * @property {ReturnType<import('./branching-graph.mjs').createBranchingGraph>} [graph]
 * @property {number} [nodeId]
 * @property {object} [memory] token-optimizer / evolution memory slice
 */

/**
 * Build a System One question pack for a chain step.
 * @param {FeedContext} ctx
 * @param {object} stepDef chain step definition
 * @param {object} [opts]
 * @param {(prompt: object) => Promise<object>|object} [opts.generate] injectable cheap LLM
 * @param {string} [opts.model] must be cheap / not high-end
 */
export async function generateJevFeed(ctx, stepDef, opts = {}) {
  const role = stepDef.feedRole || "feed_generation";
  const route = routeModel({ role, requestedModel: opts.model, tokenHeavy: true });
  if (opts.model) assertModelPolicy(role, opts.model);

  const base = buildDeterministicFeed(ctx, stepDef);
  if (!opts.generate) {
    return {
      ...base,
      route,
      source: "deterministic_feed",
      feedFingerprint: fingerprint(base),
    };
  }

  const refined = await opts.generate({
    role,
    route,
    intent: ctx.intent,
    innovation: ctx.innovation,
    focus: ctx.focus,
    step: stepDef,
    draft: base,
  });
  return {
    ...base,
    ...refined,
    questions: refined.questions || base.questions,
    state: refined.state || base.state,
    route,
    source: "cheap_llm_feed",
    feedFingerprint: fingerprint({ state: refined.state || base.state, questions: refined.questions || base.questions }),
  };
}

function buildDeterministicFeed(ctx, stepDef) {
  const intent = ctx.intent || "unspecified game";
  const innovation = ctx.innovation || "none stated";
  const focus = ctx.focus || "core loop";
  const kind = stepDef.jevKind || "choice";

  const novelty = noveltyQuestionPack({ intent, innovation, focus });
  const state = {
    intent,
    innovation,
    focus,
    rigor: ctx.brief?.rigor || "minimal",
    player_promise: ctx.brief?.playerPromise || null,
    node: ctx.graph && ctx.nodeId != null ? ctx.graph.nodeLabel(ctx.nodeId) : null,
    memory_hints: compressMemoryHints(ctx.memory),
    ...novelty.stateExtras,
  };

  /** @type {Record<string, object>} */
  let questions = {};

  if (kind === "novelty_gate") {
    questions = { ...novelty.questions };
  } else if (kind === "skill_select" || kind === "choice") {
    const criteria =
      stepDef.criteria ||
      (ctx.graph && ctx.nodeId != null
        ? neighborsAsChoiceCriteria(ctx.graph, ctx.nodeId, stepDef.choiceLimit || 6).criteria
        : defaultSkillCriteria(stepDef));
    questions = {
      [stepDef.answerKey || "select"]: {
        type: "choice",
        instructions:
          stepDef.instructions ||
          `Given intent, innovation, and focus, which option best advances a novel variant or complete break (never a stock clone or pop-culture reskin)?`,
        criteria,
      },
    };
  } else if (kind === "score") {
    questions = {
      [stepDef.answerKey || "score"]: {
        type: "score",
        instructions:
          stepDef.instructions ||
          `Score distinctive break from stock genre and pop culture (also reused as token budget multiplier).`,
        criteria: stepDef.scoreCriteria || [
          "Stock clone",
          "Light twist",
          "Clear break",
          "Hostile or unprecedented",
        ],
      },
    };
  } else if (kind === "noul") {
    questions = {
      [stepDef.answerKey || "ready"]: {
        type: "noul",
        instructions:
          stepDef.instructions ||
          `Is the current phase ready to advance given the brief and evidence so far?`,
        criteria: stepDef.noulCriteria || {
          true: "Evidence and brief gates for this phase are met.",
          false: "Material gaps remain before advancing.",
        },
      },
    };
  } else if (kind === "box" || kind === "visual_qa") {
    questions = {
      subject_present: {
        type: "noul",
        instructions: stepDef.presenceInstructions || "Is the focus subject clearly visible in `capture`?",
      },
      [stepDef.answerKey || "focus_box"]: {
        type: "box",
        instructions: stepDef.instructions || "the region of `capture` that most needs lookdev attention given `focus`",
      },
    };
  } else if (kind === "batch_stage_gate") {
    questions = {
      phase_ready: {
        type: "noul",
        instructions: "Is this production stage ready to advance?",
        criteria: {
          true: "Stage exit criteria are met.",
          false: "Stage exit criteria are not met.",
        },
      },
      next_skill: {
        type: "choice",
        instructions: "Which specialist skill should load next?",
        criteria: stepDef.criteria || defaultSkillCriteria(stepDef),
      },
      innovation_fit: {
        type: "score",
        instructions: "How far does this slice break from stock genre and pop-culture expectations?",
        criteria: ["Stock clone", "Light twist", "Clear break", "Hostile or unprecedented"],
      },
      clone_risk: novelty.questions.clone_risk,
    };
  } else {
    questions = {
      check: {
        type: "noul",
        instructions: stepDef.instructions || "Does the state support continuing?",
      },
    };
  }

  // Optional pruned questions from memory (token optimization).
  if (ctx.memory?.pruneQuestionKeys?.length) {
    for (const key of ctx.memory.pruneQuestionKeys) {
      if (questions[key] && Object.keys(questions).length > 1) delete questions[key];
    }
  }

  return { state, questions, assets: stepDef.assets || undefined };
}

function defaultSkillCriteria(stepDef) {
  return (
    stepDef.criteria || {
      greybox_and_feel: "Prove fun in flat boxes before art",
      engine_3d_threejs: "Browser 3D world and lookdev",
      engine_2d_phaser: "Browser 2D / pixel maps",
      audio_and_music: "Adaptive soundtrack and musical SFX",
      package_and_ship: "QA evidence, intro video, packaging",
      other: "None of the listed skills",
    }
  );
}

function compressMemoryHints(memory) {
  if (!memory) return null;
  return {
    avg_input_tokens: memory.avgInputTokens ?? null,
    high_yield_questions: (memory.highYieldQuestions || []).slice(0, 5),
    low_yield_questions: (memory.lowYieldQuestions || []).slice(0, 5),
    preferred_nodes: (memory.preferredNodes || []).slice(0, 5),
  };
}
