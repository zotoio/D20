---
generated: 2026-12-30 01:00
sourceChecksum: "359219086"
cruxLevel: 40
beforeTokens: 430
afterTokens: 443
reducedBy: -3%
confidence: 97%
---

> [!IMPORTANT]
> Generated file - do not edit!

# Rooms, Lobby, Matchmaking and State Sync

```crux
⟦CRUX:rooms-and-matchmaking.md
Ρ{Rooms, lobby, matchmaking, state sync; server entry, co-op, what to replicate}

Λ.server{server/index.ts
  import { defineServer, defineRoom, LobbyRoom } from "colyseus";
  import { ArenaRoom } from "./ArenaRoom";

  const server = defineServer({
    rooms: {
      lobby: defineRoom(LobbyRoom),
      arena: defineRoom(ArenaRoom).filterBy(["mode"]).enableRealtimeListing(),
    },
  });
  await server.listen(Number(process.env.PORT ?? 2567), "127.0.0.1");
}

R.loopback{keep the loopback host until the security hardening reference is applied}

R.matchmaking{
 quick match→client.joinOrCreate("arena", { mode: "duel" })
 private game→client.create("arena", options), then share room.roomId
 join a friend→client.joinById(roomId)
 server browser→join lobby, which lists rooms that call enableRealtimeListing()
}

R.room{
 ⊛server authoritative; validate every message with validate(z.object(...), handler); step simulation inside this.setSimulationInterval((dt) => ..., 1000 / 20)
 compact state with schema({ ... }) from @colyseus/schema v5 and t.number(), t.string(), t.map(...), t.array(...); replicate only gameplay-relevant state; keep transient VFX and particles client-local
 set this.maxClients; validate join options in onAuth(); await this.allowReconnection(client, 15) in onLeave() for non-consented disconnects so brief Wi-Fi drops do not destroy matches
 turn-based games use the same rooms; apply each validated move in the message handler instead of a simulation tick
}
⟧
```
