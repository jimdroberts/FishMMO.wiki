# SceneServerSystem Tutorial

## Introduction

The `SceneServerSystem` is a core server-side component in FishMMO-Unity responsible for managing the lifecycle, state, and database synchronization of world scenes on a dedicated scene server. It handles scene loading/unloading, tracks player presence, coordinates with the database, and ensures that scenes are available and up-to-date for player connections.

---

## Features

- **Scene Lifecycle Management:** Handles loading, unloading, and tracking of Unity scenes on the server.
- **Database Synchronization:** Registers the server and its scenes in the database, sends periodic heartbeat pulses, and updates scene status.
- **Player Tracking:** Adjusts scene character counts on player connect/disconnect and ensures accurate population data.
- **Event-Driven:** Subscribes to network and character events for real-time updates.
- **Stale Scene Handling:** Detects and unloads stale scenes based on configurable timeouts.
- **Scene Caching:** Maintains mappings for quick lookup and efficient scene management.

## Usage

### Initialization
- The system is initialized once via `InitializeOnce()`, which:
  - Registers the server in the database.
  - Subscribes to scene and server connection events.
  - Hooks into character load/disconnect events.

---

### Scene Loading
- Scene load requests are dequeued from the database and processed with `ProcessSceneLoadRequest()`.
- On successful load, `ProcessScene()` adds the scene to internal mappings and sets up a physics ticker.
- Scene status is updated in the database.

---

### Scene Unloading
- Scenes are unloaded either due to staleness or explicit requests via `UnloadScene()`.
- Unloading removes the scene from both the server and the database.

---

### Player Management
- On player connect/disconnect, the system adjusts the character count for the relevant scene instance.
- Scene instance details can be queried with `TryGetSceneInstanceDetails()`.

---

### Heartbeat and Polling
- The system sends periodic pulses to the database with current character counts and processes scene state in `LateUpdate()`.
- Stale scenes are detected and unloaded automatically.

---

## Customization & Extension

- **Timeouts:** Adjust the `StaleSceneTimeout` in global settings to control how long scenes remain loaded without activity.
- **Event Hooks:** Extend or override event handlers (e.g., `CharacterSystem_OnDisconnect`, `SceneManager_OnLoadEnd`) for custom logic.
- **Database Integration:** Integrate with custom database logic by modifying the service calls (e.g., `SceneService`, `SceneServerService`).
- **Scene Details:** Extend `SceneInstanceDetails` for additional per-scene metadata.

---

## Best Practices

- Always ensure the database context is valid before performing operations.
- Use the provided event hooks to keep scene and player data in sync.
- Regularly monitor logs for warnings about duplicate scene handles or failed loads.
- Tune heartbeat and timeout settings based on server load and player activity patterns.
- Clean up all event subscriptions in `Destroying()` to prevent memory leaks.