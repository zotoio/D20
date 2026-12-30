---
generated: 2026-12-30 01:00
sourceChecksum: "989127020"
cruxLevel: 40
beforeTokens: 233
afterTokens: 262
reducedBy: -12%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Head, Face and Body Control

```crux
⟦CRUX:face-and-body.md
Ρ{Head/face/body control; player steers with head, face or body instead of a hand}

R.start{start from the module in the hand input reference; swap HandLandmarker for FaceLandmarker or PoseLandmarker; download the matching model file; record its SHA-256 next to the file}

R.map{
 Head position→FaceLandmarker; result faceLandmarks[0]; numFaces: 1; follow landmark 1 (nose tip)
 Body lean or arms→PoseLandmarker; result landmarks[0]; numPoses: 1; follow 0 nose, 11 and 12 shoulders, 15 and 16 wrists
}

R.same{
 keep the same rules as for hands: mirror, dead zone, smoothing under 0.1 s, neutral when tracking is lost
 measure against body size (e.g. shoulder width or face width), ¬pixels
 consent, self-hosting, the content security policy and the keyboard fallback apply unchanged
}
⟧
```
