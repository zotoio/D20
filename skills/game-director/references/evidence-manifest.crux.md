---
generated: 2026-12-30 01:00
sourceChecksum: "3546142283"
cruxLevel: 40
beforeTokens: 494
afterTokens: 570
reducedBy: -15%
confidence: 96%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Evidence Manifest Contract

```crux
⟦CRUX:evidence-manifest.md
Ρ{declare viewport+gameplay states required for a verification pass in artifacts/evidence.json before running package-and-ship/scripts/inspect_canvas.mjs and game-director/scripts/check_evidence.py}

E.schema{recipe verbatim}
    {
      "runId": "20261223-pass-1",
      "seed": 42,
      "captures": [
        {
          "id": "desktop-title",
          "mobile": false,
          "state": "title",
          "screenshot": "artifacts/captures/desktop-title.png",
          "report": "artifacts/captures/desktop-title.json"
        },
        {
          "id": "desktop-active",
          "mobile": false,
          "state": "active",
          "screenshot": "artifacts/captures/desktop-active.png",
          "report": "artifacts/captures/desktop-active.json"
        },
        {
          "id": "mobile-active",
          "mobile": true,
          "state": "active",
          "screenshot": "artifacts/captures/mobile-active.png",
          "report": "artifacts/captures/mobile-active.json"
        }
      ]
    }

E.hooks{optional Game Test Hook Contract; expose gated window.__GAME_TEST_HOOKS__ (disabled|omitted in production releases unless ?qa=1 explicitly allowed in preview builds) so headless QA can jump deterministically to states w/o fragile timing sleeps}
    export interface GameTestHooks {
      setSeed?(seed: number): void;
      setState?(state: string): Promise<void> | void;
      step?(frames?: number): void;
      getDiagnostics?(): {
        state: string;
        score?: number;
        drawCalls?: number;
        triangles?: number;
        fps?: number;
        entities?: number;
      };
    }

R{
 fresh runId per verification pass so stale screenshots from an earlier revision cannot satisfy the current manifest
 ¬remove a failing capture slot from the manifest just to make the checker exit 0
 check_evidence.py verifies artifact existence, run-ID freshness, and non-blank/error-free reports — it does not replace actually looking at the screenshots and playing the loop}
⟧
```
