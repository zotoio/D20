---
generated: 2026-12-30 01:00
sourceChecksum: "1439199587"
cruxLevel: 40
beforeTokens: 343
afterTokens: 377
reducedBy: -10%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Control Feel and Testing

```crux
⟦CRUX:feel-and-testing.md
Ρ{Control feel+testing; choose gesture actions, fix jittery control, test camera input}

R.actions{
 gestures are slower and noisier than keys; pick steering, rough aiming, open and close, or holding a pose; avoid precise jumps and fast combos
 keep keyboard or touch working; players may have no camera, refuse access, or be unable to hold a hand up
 an arm held up tires in about a minute; keep rounds short
}

R.steady{
 Smooth the position, but keep the delay under 0.1 s
 Dead zone in the middle, about 12% of the range, so a resting hand means straight ahead
 Two limits for on and off: pinch starts below 0.3 and ends above 0.45, so it does not flicker
 Measure against hand size, ¬pixels, so it works near and far
 Mirror left and right; players expect a mirror
 Hand lost: return to neutral at once, and pause if it stays lost for more than a second
 Show what the camera sees as a small outline, so players can correct their position
}

R.test{check four cases: allowed, refused, no camera, and hand leaving the picture; Chromium can use a recorded hand instead of a camera with --use-fake-device-for-media-stream --use-file-for-fake-video-capture=hand.y4m; automated tests cannot judge comfort, so ask the user to play a full round}
⟧
```
