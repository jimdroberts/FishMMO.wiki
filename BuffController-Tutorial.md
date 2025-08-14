# BuffController Tutorial

## Introduction

`BuffController` is a component in FishMMO-Unity that manages the application, ticking, and removal of buffs and debuffs for a character. It handles stacking, duration, network synchronization, and event-driven updates, providing a robust system for MMO-style status effects.

---

## 1. What is BuffController?

- Inherits from `CharacterBehaviour` and implements `IBuffController`.
- Tracks all active buffs for a character using a dictionary keyed by template ID.
- Handles buff application, stacking, ticking, expiration, and removal.
- Integrates with the network to synchronize buff state between server and client.

---

## 2. Key Features

- **Buff Application & Stacking**: Supports applying new buffs, stacking existing ones, and resetting durations.
- **Ticking & Expiration**: Updates buff timers each frame, triggers tick effects, and handles expiration or stack reduction.
- **Network Synchronization**: Reads and writes buff state over the network, and listens for server broadcasts to update buffs on the client.
- **Event-Driven**: Exposes events for buff/debuff addition, removal, and ticking, making it easy to connect to UI and other systems.

---

## 3. Basic Usage

### Adding BuffController to a Character
- Attach `BuffController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Applying a Buff
```csharp
// Example: Apply a buff by template
buffController.Apply(buffTemplate);
```

### Removing a Buff
```csharp
// Example: Remove a buff by template ID
buffController.Remove(buffTemplate.ID);
```

### Listening for Buff Events
```csharp
IBuffController.OnAddBuff += (buff) => { /* Show buff icon */ };
IBuffController.OnRemoveBuff += (buff) => { /* Remove buff icon */ };
```

---

## 4. Client/Server Synchronization

- **Payloads**: Reads and writes buff state over the network for synchronization.
- **Broadcasts**: On the client, registers for buff add/remove broadcasts from the server.
- **State Reset**: Clears all buffs on character reset or respawn.
- **Ownership**: Only the owning client receives and processes buff updates.

---

## 5. Extending BuffController

- Override virtual methods to add custom logic for buff application, removal, or ticking.
- Use the provided events to connect buffs to UI, notifications, or gameplay systems.
- Add new buff types or logic by extending the buff data structures and handling them in your derived class.

---

## 6. Best Practices

- Use template IDs to uniquely identify each buff.
- Always clear/reset buff state on character respawn or reset.
- Use events to keep UI and gameplay logic decoupled from the core buff system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.
- Avoid modifying the buff dictionary during iteration; use a temporary list for removals.