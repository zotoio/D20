# Generate questions — d20

Ask these via `askQuestion` **after** theme is selected. Enum-backed options;
the user can pick **Other** for free-form text when needed.

Do **not** ask which model the suite is for. Suites are model-agnostic;
`/run-prompt-suite` collects the eval model via `askQuestion` or `--model`.

1. **task_families** — Task families to cover (`allow_multiple: true`)
   - Studio director / skill routing
   - 2D or 3D engine work
   - Asset pipeline
   - Physics / audio / multiplayer
   - Visual QA / shipping
   - Other

   Default to director + engine + visual QA when nothing else is selected.

2. **domain_focus**
   - General studio
   - Browser 2D
   - Browser 3D
   - Native engines
   - Shipping / release

3. **difficulty**
   - Intro
   - Mixed (recommended default)
   - Production-hard

4. **output_size**
   - Small (~12 prompts)
   - Medium (~30 prompts) (recommended default)
   - Large (~60 prompts)

5. **languages** (`allow_multiple: true`)
   - JavaScript
   - TypeScript
   - Python
   - Other

   Default to JavaScript when the user selects nothing else.

6. **constraints**
   - Standard D20 studio constraints (default — follow standing studio rules; no secrets; no unpaid live publishes)
   - Custom constraints (Other)

7. **output_path** — Where to save the suite JSON (show the derived default in the label):
   - Save to `prompt-suites/suites/<slug>-suite.json` (auto-derived from theme + domain + size)
   - Custom path under `prompt-suites/suites/` (Other)
   - Cancel

Derive `<slug>` as `<theme>-<domain>-<size>` (lowercase, non-alphanumeric runs → `-`).
Example: `d20-general-medium-suite.json`.
