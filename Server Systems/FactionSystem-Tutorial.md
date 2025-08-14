# FactionSystem Tutorial

## Introduction

`FactionSystem` is a server-side component in FishMMO-Unity responsible for managing player faction updates and broadcasting changes to clients. It listens for faction update events, updates the database, and ensures that players are notified of changes to their faction standings. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing faction logic in your MMO server.

---

## Features

- Subscribes to faction update events from controllers
- Broadcasts faction changes to the player client
- Updates the database with new faction values
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `FactionSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it subscribes to `IFactionController.OnUpdateFaction` events.
- On destruction (`Destroying()`), it unsubscribes from these events to prevent memory leaks.

---

### Faction Update Flow
- When a character's faction is updated, the system:
  1. Validates the character and faction data.
  2. Updates the database with the new faction value.
  3. Broadcasts the update to the player client using `FactionUpdateBroadcast`.

---

### Key Methods
- `InitializeOnce()`: Subscribes to faction update events.
- `Destroying()`: Unsubscribes from events for cleanup.
- `IFactionController_OnUpdateFaction(ICharacter, Faction)`: Handles faction updates and broadcasts changes.

---

## Customization & Extension

- **Faction Logic:** Extend to support additional faction-related features (e.g., reputation rewards, penalties).
- **Events/Logging:** Add events or logs for faction changes and updates.

---

## Best Practices

- Always validate character and faction data before processing updates.
- Unsubscribe from events on destruction to avoid memory leaks.
- Test faction updates with various edge cases (multiple factions, rapid changes, etc.).