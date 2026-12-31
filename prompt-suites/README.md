# D20 prompt suites

This repository hosts its own theme packs, suites, and results. The installed
**model-analysis-tools** plugin supplies the generator, runner, scorer, and
toolkit packs. Consumer packs live here under `prompt-suites/themes/`.

From this repo:

```bash
# list toolkit + D20 packs
python3 "${CURSOR_PLUGIN_ROOT}/skills/prompt-suite-themes/scripts/list_theme_packs.py"
node "${CURSOR_PLUGIN_ROOT}/bin/model-analysis.mjs" themes
node "${CURSOR_PLUGIN_ROOT}/bin/model-analysis.mjs" suites

# generate or refresh a pack
# /generate-theme-pack

# generate a suite of the d20 kind
# /generate-prompt-suite

# run the suite
# /run-prompt-suite prompt-suites/suites/d20-mini-suite.json

# product evals for D20 skills
pnpm run eval
# /z-eval-execute
```

Plugin MCP resolves this workspace from `CURSOR_PROJECT_DIR` when the plugin
process cwd is the plugin root. Copy `.env.example` to `.env` and set
`CURSOR_API_KEY` before `pnpm run eval:full`.
