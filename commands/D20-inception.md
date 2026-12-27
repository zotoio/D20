---
name: D20-inception
description: >-
  Plan a game with the D20 inception template (game-director stages 1–4) via Zoto Spec System,
  then hand off to /z-spec-create.
---

# D20-inception

Start a **spec-backed game plan** before building. Ensures **Zoto Spec System** (>=0.9.0) is available, runs the bundled inception template, adapts interview depth to complexity, and writes brief/plan artifacts in the workspace.

## Usage

```
/D20-inception
/D20-inception "You pilot a salvage drone through a collapsing station and power dies"
/D20-inception @design/notes.md
```

## Instructions

1. Load and follow **`d20-inception`** (`skills/d20-inception/SKILL.md`).
2. Run **`ensure-spec-system.mjs`** before any interview questions.
3. Delegate template mechanics to installed **`zoto-spec-inception`** (never reimplement the engine in D20).
4. Use **`askQuestion`** for all user choices.

## Related

- `game-director` — eight-stage build orchestration after planning
- `/z-spec-create` — engineering spec from captured brief