/**
 * Route work by role: high-end models for design / human-interaction qualitative
 * review only; token-heavy generation to cheap LLMs; decisions to Jev; scaffolds
 * to deterministic code.
 */

/** @typedef {"high_end" | "cheap_llm" | "jev" | "deterministic"} ModelTier */

/**
 * @typedef {object} RouteDecision
 * @property {ModelTier} tier
 * @property {string} reason
 * @property {string} [suggestedModel]
 * @property {boolean} allowSpend
 */

const HIGH_END_HINT =
  /opus|astra|claude-opus|claude-fable|o3\b|gpt-5|gemini-.*-(ultra|pro)|muse-wonder|sonnet-4|reasoning/i;

/** Roles that may use Opus / Astra / other high-end models. */
export const HIGH_END_ROLES = new Set(["qualitative_review", "human_interaction", "design_review"]);

/** Roles that must never burn high-end context windows. */
export const TOKEN_HEAVY_ROLES = new Set([
  "feed_generation",
  "candidate_gen",
  "rubric_draft",
  "state_compress",
  "bulk_summarize",
  "asset_batch",
]);

/** Roles owned by Jev System One. */
export const JEV_ROLES = new Set([
  "decision",
  "gate",
  "noul",
  "choice",
  "score",
  "box",
  "stage_gate",
  "skill_select",
  "visual_qa",
]);

/**
 * @param {object} input
 * @param {string} input.role
 * @param {string} [input.requestedModel]
 * @param {boolean} [input.tokenHeavy]
 * @param {boolean} [input.needsImages]
 */
export function routeModel(input) {
  const role = String(input.role || "decision");
  const requested = input.requestedModel || "";
  const looksHighEnd = HIGH_END_HINT.test(requested);

  if (HIGH_END_ROLES.has(role)) {
    return {
      tier: "high_end",
      reason: `Role ${role} is reserved for design / qualitative human-interaction review.`,
      suggestedModel: requested || "high-end-reviewer",
      allowSpend: true,
    };
  }

  if (TOKEN_HEAVY_ROLES.has(role) || input.tokenHeavy) {
    if (looksHighEnd) {
      return {
        tier: "cheap_llm",
        reason: `Refused high-end model for token-heavy role ${role}; use cheap LLM or deterministic feed.`,
        suggestedModel: "cheap-feed",
        allowSpend: true,
      };
    }
    return {
      tier: "cheap_llm",
      reason: `Role ${role} is token-heavy — generate Jev feed with a cheap model.`,
      suggestedModel: requested || "cheap-feed",
      allowSpend: true,
    };
  }

  if (JEV_ROLES.has(role) || input.needsImages) {
    return {
      tier: "jev",
      reason: `Role ${role} is a System One decision${input.needsImages ? " (images/Box)" : ""}.`,
      suggestedModel: input.needsImages ? "jev-1.14.0" : "jev-latest",
      allowSpend: true,
    };
  }

  if (looksHighEnd) {
    return {
      tier: "deterministic",
      reason: `High-end model requested for non-review role ${role}; fall back to deterministic code.`,
      suggestedModel: "code",
      allowSpend: false,
    };
  }

  return {
    tier: "deterministic",
    reason: `Role ${role} runs as deterministic code.`,
    suggestedModel: "code",
    allowSpend: false,
  };
}

/**
 * Guard: throw if a caller tries to assign Opus/Astra to token-heavy work.
 * @param {string} role
 * @param {string} [model]
 */
export function assertModelPolicy(role, model) {
  const decision = routeModel({ role, requestedModel: model, tokenHeavy: TOKEN_HEAVY_ROLES.has(role) });
  if (HIGH_END_HINT.test(model || "") && decision.tier !== "high_end") {
    const err = new Error(
      `Model policy: ${model} cannot run role "${role}" (${decision.reason})`,
    );
    err.code = "MODEL_POLICY";
    err.route = decision;
    throw err;
  }
  return decision;
}
