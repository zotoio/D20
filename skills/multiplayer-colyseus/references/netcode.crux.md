---
generated: 2026-12-30 01:00
sourceChecksum: "3787487608"
cruxLevel: 40
beforeTokens: 946
afterTokens: 996
reducedBy: -5%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Client Prediction, Interpolation and Reconnection

```crux
⟦CRUX:netcode.md
Ρ{Client prediction, interpolation, reconnection; remote jitter, local lag, brief drops ending matches}

R.rules{
 clients send input intents ({ seq, dx, dy, action }); ¬final coordinates, health, or score; shared recipe uses dx and dz on ground plane
 interpolate remote entities between server snapshots (100 ms buffer)
 predict local player; reconcile smoothly against acknowledged seq; server copies last applied seq into player state (lastSeq in recipes)
 keep transient VFX and particles client-local
}

Λ.smoothing{client/smoothing.ts
  import type { Room } from "@colyseus/sdk";
  import type { ArenaState } from "../shared/ArenaState";

  const DELAY_MS = 100;
  type Sample = { at: number; x: number; z: number };

  export function interpolator(room: Room<any, ArenaState>) {
    const history = new Map<string, Sample[]>();
    room.onStateChange((state) => {
      const at = performance.now();
      state.players.forEach((player, id) => {
        const samples = history.get(id) ?? [];
        samples.push({ at, x: player.x, z: player.z });
        if (samples.length > 20) samples.shift();
        history.set(id, samples);
      });
      for (const id of history.keys()) if (!state.players.has(id)) history.delete(id);
    });

    return (id: string, now = performance.now()): Sample | undefined => {
      const samples = history.get(id);
      if (!samples) return undefined;
      const when = now - DELAY_MS;
      const next = samples.findIndex((sample) => sample.at >= when);
      if (next === -1) return samples[samples.length - 1];
      if (next === 0) return samples[0];
      const a = samples[next - 1]!;
      const b = samples[next]!;
      const k = (when - a.at) / (b.at - a.at);
      return { at: when, x: a.x + (b.x - a.x) * k, z: a.z + (b.z - a.z) * k };
    };
  }

  export function predictor(speed = 6, bound = 15) {
    const position = { x: 0, z: 0 };
    let seq = 0;
    let pending: { seq: number; x: number; z: number }[] = [];
    const clamp = (value: number) => Math.max(-bound, Math.min(bound, value));

    return {
      position,
      step(dx: number, dz: number, dt: number) {
        const scale = 1 / Math.max(1, Math.hypot(dx, dz));
        position.x = clamp(position.x + dx * scale * speed * dt);
        position.z = clamp(position.z + dz * scale * speed * dt);
        pending.push({ seq: ++seq, x: position.x, z: position.z });
        return seq;
      },
      reconcile(server: { x: number; z: number; lastSeq: number }) {
        const acked = pending.find((entry) => entry.seq === server.lastSeq);
        if (!acked) return;
        pending = pending.filter((entry) => entry.seq > server.lastSeq);
        const ex = server.x - acked.x;
        const ez = server.z - acked.z;
        const blend = Math.hypot(ex, ez) > 2 ? 1 : 0.2;
        for (const point of [position, ...pending]) {
          point.x += ex * blend;
          point.z += ez * blend;
        }
      },
    };
  }
}

R.tick{use same speed and bounds as server; call step at server tick rate (20 Hz), idle ticks included; send its seq with the input}

Λ.send{
  const seq = local.step(dx, dz, 1 / 20);
  room.send("input", { seq, dx, dz });
}

R.reconcile{call local.reconcile(state.players.get(room.sessionId)!) from room.onStateChange}

R.reconnect{
 server: await this.allowReconnection(client, 15) in onLeave() for non-consented disconnects, as in the recipes
 client: @colyseus/sdk retries on its own; show banner from room.onDrop(...) and clear it in room.onReconnect(...)
 automatic retry only starts once the room has been joined for room.reconnection.minUptime milliseconds
 after page reload: client.reconnect(token) with saved room.reconnectionToken
}
⟧
```
