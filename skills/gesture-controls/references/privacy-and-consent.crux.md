---
generated: 2026-12-30 01:00
sourceChecksum: "417391719"
cruxLevel: 40
beforeTokens: 374
afterTokens: 418
reducedBy: -12%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Camera Consent and Blocking Usage Reports

```crux
⟦CRUX:privacy-and-consent.md
Ρ{Camera consent + blocking usage reports; asking for camera permission, or blocking the library's usage reporting to Google}

R.library{
 ⊛it reports usage metrics to Google about once a minute (confirmed by watching its requests); security review saw @mediapipe/tasks-vision@1.5.0 call odml.pa.googleapis.com/v1/log after 60 seconds
 camera pictures are processed on the device
 Google's notice makes you responsible for telling players and getting consent where the law requires it
}

R.ask{
 only after a button press, with a sentence saying what it is for and that pictures stay on the device
 stop the camera when the player leaves the mode
 ¬record or upload camera pictures
}

R.block{serve the game with a content security policy containing connect-src 'self'; in testing this stopped the request and hand tracking kept working; add other addresses only if the game needs them
 send the policy as a header, or put it in index.html as <meta http-equiv="Content-Security-Policy" content="...">
}

Λ.csp{
  default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' blob:; worker-src 'self' blob:; connect-src 'self'
}

R.csp_notes{style-src 'unsafe-inline' is only needed when code sets styles from strings; Vite's dev server needs ws://127.0.0.1:* in connect-src; leave that out of the release build}
⟧
```
