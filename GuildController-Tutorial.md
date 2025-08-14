# GuildController Tutorial

## Introduction

`GuildController` is a component in FishMMO-Unity that manages a character's guild membership, events, and synchronization. It provides a robust, event-driven system for MMO-style guild features, including invites, membership, ranks, and networked updates.

---

## 1. What is GuildController?

- Inherits from `CharacterBehaviour` and implements `IGuildController`.
- Tracks the character's guild ID, rank, and membership state.
- Handles guild invites, member addition/removal, and leaving a guild.
- Integrates with the network to synchronize guild state between server and client.
- Exposes events for all major guild actions, making it easy to connect to UI and other systems.

---

## 2. Key Features

- **Guild Membership**: Tracks the character's guild ID and rank, and manages membership state.
- **Event-Driven**: Exposes events for guild invites, member addition/removal, leaving, and results.
- **Network Synchronization**: Listens for server broadcasts to update guild state on the client.
- **State Reset**: Handles guild state changes on character reset or respawn.

---

## 3. Basic Usage

### Adding GuildController to a Character
- Attach `GuildController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Handling Guild Events
```csharp
// Example: Listen for guild events
guildController.OnReceiveGuildInvite += (inviterId) => { /* Show invite UI */ };
guildController.OnAddGuildMember += (charId, guildId, rank, location) => { /* Update member list */ };
guildController.OnRemoveGuildMember += (memberId) => { /* Remove from UI */ };
guildController.OnLeaveGuild += () => { /* Handle leaving guild */ };
guildController.OnReceiveGuildResult += (result) => { /* Show result message */ };
```

---

## 4. Client/Server Synchronization

- **Broadcasts**: On the client, registers for guild-related broadcasts from the server.
- **State Reset**: Handles guild state changes on character reset or respawn.
- **Ownership**: Only the owning client receives and processes guild updates.

---

## 5. Best Practices

- Use unique IDs for each guild and member to avoid conflicts.
- Always clear/reset guild state on character respawn or state reset.
- Use events to keep UI and gameplay logic decoupled from the core guild system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.