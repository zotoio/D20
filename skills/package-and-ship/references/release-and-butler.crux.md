---
generated: 2026-12-30 01:00
sourceChecksum: "2868296017"
cruxLevel: 40
beforeTokens: 605
afterTokens: 575
reducedBy: 5%
confidence: 96
---

> [!IMPORTANT]
> Generated file - do not edit!

# itch.io Release with `butler`

```crux
⟦CRUX:release-and-butler.md
Ρ{itch.io release w/ butler; upload|publish a build to itch.io}
Κ{script paths relative to package-and-ship; run cmds from game project+prefix that folder}

Γ.release{Rung 8; human approval required before any live publish
 1. No Docker Hub publish. Never build-and-push|publish container images to Docker Hub. Keep local GPU and dev workflows local and loopback-only
 2. Security scans first (see shipping-security.crux.md): secret scan, agent-surface scan, dependency audits, strict CSP (never "csp": null), zero .ckpt/.pt/.bin LoRAs
 3. Authenticate w/ BUTLER_API_KEY environment variable. Never commit butler_creds; never enable BUTLER_DEBUG_PORT on non-localhost
 4. Validate build folder (symlinks, permissions, reserved Windows names): butler validate dist/
 5. Preview without mutating itch.io:
    butler push --dry-run --if-changed --userversion 1.0.0 dist/ youruser/your-game:html5
    butler push-preview dist/ youruser/your-game:html5
 6. Get approval. Show dry-run summary (target channel, version, file count and size); wait for explicit approval
 7. Publish only after approval. Plugin pre-tool hook requires ALLOW_LIVE_PUBLISH=1 on a live push:
    ALLOW_LIVE_PUBLISH=1 butler push --if-changed --userversion 1.0.0 dist/ youruser/your-game:html5
    butler status youruser/your-game
 8. Never run butler upgrade --force unattended in CI; pin official butler release checksums instead
}

Κ.channels{
 Web playable: user/game:html5 (directory containing index.html, built w/ base: "./")
 Windows: user/game:windows
 macOS: user/game:osx
 Linux: user/game:linux
}

Λ.script{
  bash scripts/butler_release.sh validate <dir>
  bash scripts/butler_release.sh dry-run <dir> <user/game:channel> <version>
  ALLOW_LIVE_PUBLISH=1 bash scripts/butler_release.sh push <dir> <user/game:channel> <version> --confirm-live
  bash scripts/butler_release.sh --help
 push refuses without --confirm-live, BUTLER_API_KEY and ALLOW_LIVE_PUBLISH=1
 hook cannot see inside the script, so the script enforces the same approval variable
}
⟧
```
