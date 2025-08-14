# PhysicsTicker Tutorial

## Introduction

The `PhysicsTicker` is a server-side Unity component in FishMMO-Unity that handles ticking (advancing) the physics simulation for a specific `PhysicsScene` using FishNet's `TimeManager` events. It enables manual, deterministic control over physics simulation in multi-scene MMO server environments, ensuring that each scene's physics are updated in sync with the server's simulation loop.

---

## Features

- **Scene-Specific Physics:** Ticks a designated `PhysicsScene` independently of Unity's default physics loop.
- **FishNet Integration:** Subscribes to FishNet's `TimeManager.OnPrePhysicsSimulation` event for precise simulation timing.
- **Manual Simulation:** Calls `PhysicsScene.Simulate(deltaTime)` to advance the scene's physics by the server's delta time.
- **Automatic Cleanup:** Unsubscribes from events and clears references on destruction to prevent memory leaks.

## Usage

### Initialization
- Call `InitializeOnce(PhysicsScene physicsScene, TimeManager timeManager)` to:
  - Assign the target physics scene and time manager.
  - Subscribe to the `OnPrePhysicsSimulation` event for simulation ticks.

---

### Physics Simulation
- On each `OnPrePhysicsSimulation` event, the ticker advances the assigned physics scene by the provided `deltaTime`.
- This ensures that physics simulation is synchronized with the server's simulation loop, not Unity's default update.

---

### Cleanup
- On destruction (`OnDestroy()`), the ticker unsubscribes from the event and clears references to avoid memory leaks or dangling event handlers.

---

## Customization & Extension

- **Multiple Scenes:** Instantiate a `PhysicsTicker` for each scene requiring independent physics simulation.
- **Custom Timing:** Extend or modify the event subscription to use different timing hooks if needed.
- **Diagnostics:** Add logging or hooks in `TimeManager_OnPrePhysicsSimulation` for debugging or profiling.

---

## Best Practices

- Always unsubscribe from events in `OnDestroy()` to prevent memory leaks.
- Use one `PhysicsTicker` per scene to ensure deterministic and isolated physics simulation.
- Integrate with FishNet's `TimeManager` for consistent server-side simulation timing.