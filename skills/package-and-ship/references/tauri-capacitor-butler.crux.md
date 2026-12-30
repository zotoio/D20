---
generated: 2026-12-30 01:00
sourceChecksum: "1199727492"
cruxLevel: 40
beforeTokens: 849
afterTokens: 844
reducedBy: 1%
confidence: 94
---

> [!IMPORTANT]
> Generated file - do not edit!

# Tauri 2 and Capacitor 9 Packaging

```crux
⟦CRUX:tauri-capacitor-butler.md
Ρ{Tauri 2 + Capacitor 9 packaging; desktop (PC, Mac, Linux) w/ Tauri 2, or iOS+Android w/ Capacitor 9}
R.refs{butler uploads: release-and-butler.crux.md; before packaging: shipping-security.crux.md}

Λ.tauri_setup{
  pnpm add @tauri-apps/api
  pnpm add -D @tauri-apps/cli
  pnpm exec tauri init
}

P.tauri{mandatory
 Require tauri >= 2.11.1 / @tauri-apps/cli >= 2.13.x (fixes CVE-2026-42184 origin confusion allowing remote pages to call local-only IPC commands)
 Replace "csp": null w/ explicit strict CSP in src-tauri/tauri.conf.json (default template leaves "csp": null). Include 'wasm-unsafe-eval' only if bundling Rapier/Jolt WASM
 Least-privilege capabilities: only Tauri v2 permissions the game uses in src-tauri/capabilities/default.json (never broad filesystem wildcards)
 Never prefix updater private keys w/ VITE_ (CVE-2023-46115 class leak into client bundles)
}

Φ.tauri_conf{hardened src-tauri/tauri.conf.json
  {
    "$schema": "https://schema.tauri.app/config/2",
    "productName": "My Game",
    "version": "1.0.0",
    "identifier": "com.example.mygame",
    "build": {
      "beforeDevCommand": "pnpm run dev",
      "devUrl": "http://127.0.0.1:5188",
      "beforeBuildCommand": "pnpm run build",
      "frontendDist": "../dist"
    },
    "app": {
      "windows": [
        {
          "title": "My Game",
          "width": 1280,
          "height": 720,
          "resizable": true
        }
      ],
      "security": {
        "csp": "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' blob:; connect-src 'self' wss://your-game-server.example;"
      }
    },
    "bundle": {
      "active": true,
      "targets": "all"
    }
  }
 Remove 'wasm-unsafe-eval' if game does not use WASM (e.g. pure Three.js|Phaser 4 without Rapier/Jolt); omit wss://... if offline single-player
}

Λ.cap_setup{current line is v9.2+
  pnpm add @capacitor/core @capacitor/ios @capacitor/android
  pnpm add -D @capacitor/cli
  pnpm exec cap init "My Game" "com.example.mygame" --web-dir dist
  pnpm run build
  pnpm exec cap add ios && pnpm exec cap add android
  pnpm exec cap sync
}

P.cap{mandatory
 Require @capacitor/android and @capacitor/ios >= 8.5.1 (or 9.2.1+); fixes CRITICAL CVE-2026-103922 (remote content loaded at the app origin via internal proxy routes)
 Strip server.url in production builds. Only use server.url temporarily for local LAN live-reload; shipping w/ it hands full native bridge origin access to that host
 Mobile gameplay readiness: viewport-fit=cover, CSS env(safe-area-inset-*) HUD padding, touch-action: none, multi-touch controls
}

Φ.cap_conf{hardened capacitor.config.ts
  import type { CapacitorConfig } from "@capacitor/cli";

  const config: CapacitorConfig = {
    appId: "com.example.mygame",
    appName: "My Game",
    webDir: "dist",
    // Do NOT set server.url in committed production config!
    android: {
      allowMixedContent: false,
    },
    ios: {
      contentInset: "automatic",
      allowsLinkPreview: false,
    },
  };

  export default config;
}
⟧
```
