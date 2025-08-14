# PetSystem Tutorial

## Introduction

`PetSystem` is a server-side component in FishMMO-Unity responsible for managing pet-related gameplay, including summoning, following, staying, releasing, and persistence. It handles pet broadcasts from clients, manages pet AI, and synchronizes pet state with the database and player characters. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing pet logic in your MMO server.

---

## Features

- Registers and handles pet-related broadcasts (follow, stay, summon, release)
- Manages pet AI for following, staying, and summoning
- Handles pet persistence and state saving in the database
- Subscribes to character and ability events for pet lifecycle management
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `PetSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers all pet-related broadcast handlers and subscribes to character and ability events.
- On destruction (`Destroying()`), it unregisters handlers and unsubscribes from events to prevent memory leaks.

---

### Pet Management Flow
- **Follow:** Handles follow requests, updates pet AI to follow the player character.
- **Stay:** Handles stay requests, updates pet AI to stay at its current position.
- **Summon:** Handles summon requests, warps the pet to the player's position.
- **Release:** Handles release requests, saves pet state and despawns the pet object.
- **Lifecycle:** Subscribes to character spawn/despawn and pet killed events for full lifecycle management.

---

### Key Methods
- `InitializeOnce()`: Registers all pet broadcast handlers and subscribes to events.
- `Destroying()`: Unregisters handlers and unsubscribes from events for cleanup.
- `OnPetFollowBroadcastReceived()`, `OnPetStayBroadcastReceived()`, `OnPetSummonBroadcastReceived()`, `OnPetReleaseBroadcastReceived()`: Handle all pet-related actions.
- `AbilityObject_OnPetSummon()`, `CharacterSystem_OnSpawnCharacter()`, etc.: Manage pet lifecycle and AI initialization.

---

## Customization & Extension

- **Pet Abilities:** Extend to support custom pet abilities, skills, or commands.
- **AI Logic:** Customize pet AI for advanced behaviors (e.g., attack, defend, fetch).
- **Events/Logging:** Add events or logs for pet actions and state changes.

---

## Best Practices

- Always validate pet controller and pet existence before processing actions.
- Unregister all event handlers on destruction to avoid memory leaks.
- Test pet management with various edge cases (no pet, rapid commands, disconnects, etc.).