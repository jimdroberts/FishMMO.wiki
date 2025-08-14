# BaseCharacter Tutorial

## Introduction

`BaseCharacter` is the abstract base class for all networked character entities in FishMMO-Unity. It provides the core structure, properties, and methods for managing character state, behaviour registration, prefab/model instantiation, and network identity. This tutorial explains how to use and extend `BaseCharacter` for your own game logic.

---

## 1. What is BaseCharacter?

- Inherits from `NetworkBehaviour` (FishNet) and implements `ICharacter`.
- Serves as the foundation for all player and NPC character entities.
- Manages character state, flags, and attached behaviours.
- Handles prefab/model instantiation and core Unity references.

---

## 2. Behaviour Registration System

- Maintains a dictionary mapping interface types to `ICharacterBehaviour` implementations.
- Allows modular, component-based design: attach multiple behaviours (e.g., movement, combat, abilities) to a character.
- Provides methods to register, unregister, and retrieve behaviours by interface type.
- Ensures each behaviour is initialized and registered only once per character.

### Example: Registering and Retrieving Behaviours

```csharp
// Register a behaviour (done automatically by CharacterBehaviour)
character.RegisterCharacterBehaviour(myMovementBehaviour);

// Retrieve a behaviour by interface
if (character.TryGet<IMovementBehaviour>(out var movement))
{
    movement.DoMove();
}
```

---

## 3. Character State and Flags

- Uses an integer `Flags` field to store bitwise state flags (e.g., status effects, states).
- Provides methods to enable/disable flags using bitwise operations.
- Override `IsTeleporting` for custom teleport logic.

---

## 4. Prefab and Model Instantiation

- Handles instantiation of race models and mesh roots (client-side only).
- Cleans up old models and attaches new ones to the correct hierarchy.
- Supports label and special point preservation during model swaps.

---

## 5. Unity Lifecycle and Initialization

- On `Awake`, caches core references (Transform, GameObject, Collider), sets the correct layer, and initializes all attached `ICharacterBehaviour` components.
- Calls `OnAwake` for custom initialization after all behaviours are set up.

---

## 6. Extending BaseCharacter

- Derive your own character classes from `BaseCharacter` to add game-specific logic (e.g., player controls, AI, stats).
- Attach custom `CharacterBehaviour` components to add modular features.
- Override virtual methods for custom initialization and state management.

---

## 7. Best Practices

- Use the behaviour registration system to keep character logic modular and maintainable.
- Always use the provided methods to register/unregister behaviours.
- Use bitwise flags for efficient state management.
- Keep model/prefab logic in the base class; put gameplay logic in derived classes or behaviours.

---

## 8. Extending BaseCharacter: NPC and PlayerCharacter

### NPC (Non-Player Character)
- `NPC` extends `BaseCharacter` to represent AI-controlled entities in the world.
- Adds logic for deterministic attribute generation using seeds, network payload reading/writing, and integration with spawners.
- Registers itself with scene object registries and manages its own attribute bonuses and randomization.
- Handles model instantiation based on race and attribute seed, ensuring consistent appearance across networked clients.
- Example features:
  - Attribute randomization and bonuses
  - Spawner/despawner logic
  - Scene registration/unregistration

### PlayerCharacter
- `PlayerCharacter` extends `BaseCharacter` to represent player-controlled avatars.
- Adds player-specific properties: account, access level, hotkeys, chat/interact timers, and instance/teleportation data.
- Integrates with Kinematic Character Controller (KCC) for advanced movement and input.
- Handles reading/writing of player state over the network, including race, model, and scene info.
- Manages hotkey setup, UI labels, and invokes events for local client start/stop and teleportation.
- Example features:
  - Hotkey and inventory management
  - Player chat and interaction cooldowns
  - KCC-based movement and input
  - Guild and display name label updates