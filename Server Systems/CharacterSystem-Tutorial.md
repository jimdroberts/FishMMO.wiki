# CharacterSystem Tutorial

## Introduction

`CharacterSystem` is a core server-side component in FishMMO-Unity responsible for managing player characters, their state, and their interactions with the world. It handles character loading, saving, spawning, despawning, teleportation, and event broadcasting, ensuring all character data is synchronized between the server, database, and clients. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing character management in your MMO server.

---

## Features

- Manages player character loading, saving, spawning, and despawning
- Handles character authentication, connection, and disconnection
- Periodically saves character data and checks for out-of-bounds characters
- Maintains mappings for fast lookup by ID, name, world, and connection
- Broadcasts character-related events (connect, disconnect, spawn, despawn, pet killed)
- Integrates with scene management and teleportation systems
- Cleans up event handlers and saves all data on shutdown

## Usage

### Initialization
- `CharacterSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers event handlers for authentication, scene loading, and character events.
- On destruction (`Destroying()`), it unregisters handlers and saves all character data to the database.

---

### Character Management Flow
- **Loading:** Handles loading characters from the database on login or scene change.
- **Spawning/Despawning:** Manages spawning and despawning of characters in the world and scene.
- **Saving:** Periodically saves all character data to the database and on shutdown.
- **Teleportation:** Handles teleporting characters between scenes and updates state accordingly.
- **Event Broadcasting:** Triggers events for connect, disconnect, spawn, despawn, and pet killed.

---

### Key Methods & Events
- `InitializeOnce()`: Registers all relevant event handlers and sets up character management.
- `Destroying()`: Unregisters handlers and saves all character data.
- `LateUpdate()`: Periodically checks for out-of-bounds characters and saves data.
- Events: `OnBeforeLoadCharacter`, `OnAfterLoadCharacter`, `OnConnect`, `OnDisconnect`, `OnSpawnCharacter`, `OnDespawnCharacter`, `OnPetKilled`.
- Mappings: `CharactersByID`, `CharactersByLowerCaseName`, `CharactersByWorld`, `ConnectionCharacters`, `WaitingSceneLoadCharacters`.

---

## Customization & Extension

- **Event Handling:** Subscribe to character events for custom logic (e.g., analytics, logging, gameplay effects).
- **Data Management:** Extend character data or add new mappings for advanced features.
- **Scene Integration:** Integrate with custom scene or world management systems.

---

## Best Practices

- Always save character data before shutdown and periodically during runtime.
- Unregister all event handlers on destruction to avoid memory leaks.
- Test character management with various edge cases (disconnects, teleports, multiple worlds, etc.).