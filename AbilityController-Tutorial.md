# AbilityController Tutorial

## Introduction

`AbilityController` is a core component in FishMMO-Unity that manages all aspects of a character's abilities, including activation, queuing, cooldowns, known abilities, and network synchronization. It is designed to work with both player and NPC characters, providing a robust and extensible system for MMO-scale ability management.

---

## 1. What is AbilityController?

- Inherits from `CharacterBehaviour` and implements `IAbilityController`.
- Handles the logic for activating, interrupting, and queuing abilities.
- Manages known abilities, ability events, and their network state.
- Provides hooks for UI updates, ability events, and client/server synchronization.

---

## 2. Key Features

- **Ability Activation & Queuing**: Supports activating abilities, queuing the next ability, and handling interrupts or cancels.
- **Cooldown & Timing**: Tracks remaining time for activations and cooldowns, and integrates with character attributes for speed/cooldown reduction.
- **Known Abilities & Events**: Maintains dictionaries and sets for all abilities and events the character knows, supporting dynamic learning and removal.
- **Network Synchronization**: Uses FishNet to synchronize ability state, seeds, and payloads between client and server for deterministic results.
- **Event-Driven**: Exposes events for UI updates, ability changes, and state resets, making it easy to connect to UI and other systems.

---

## 3. Basic Usage

### Adding AbilityController to a Character
- Attach `AbilityController` to your character prefab (player or NPC).
- Ensure it is registered as a `CharacterBehaviour` so it is initialized and managed by the character entity.

### Activating an Ability
```csharp
// Example: Activate an ability by ID
abilityController.ActivateAbility(abilityID);
```

### Listening for Ability Events
```csharp
abilityController.OnAddAbility += (ability) => { /* Update UI or logic */ };
abilityController.OnInterrupt += () => { /* Handle interrupts */ };
```

---

## 4. Client/Server Synchronization

- **Seeds & RNG**: Uses deterministic seeds for ability randomization, ensuring consistent results across networked clients and the server.
- **Payloads**: Reads and writes ability state over the network, synchronizing known abilities, events, and activation state.
- **Ownership**: Only the owning client can activate or queue abilities; others are disabled for remote characters.
- **Broadcasts**: Registers and unregisters for ability-related network broadcasts on client start/stop.

---

## 5. Extending AbilityController

- Override virtual methods to add custom logic for ability activation, interruption, or event handling.
- Use the provided events to connect ability state to UI, effects, or other gameplay systems.
- Add new ability types or events by extending the known ability/event sets and handling their logic in your derived class.

---

## 6. Best Practices

- Keep ability logic modular by using events and separating UI from core logic.
- Use deterministic seeds for any randomization to ensure fair and synchronized gameplay.
- Always clear/reset ability state on character respawn or reset.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.