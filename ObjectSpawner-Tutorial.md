# ObjectSpawner Tutorial

## Introduction

`ObjectSpawner` is a powerful component in FishMMO-Unity for managing the spawning and respawning of networked objects in the game world. It supports various spawn types, respawn conditions, object pooling, and integrates tightly with Unity and FishNet networking.

---

## 1. What is ObjectSpawner?

- Inherits from `NetworkBehaviour` and requires a `NetworkObject` component.
- Manages the lifecycle of spawnable objects (NPCs, resources, etc.) in the world.
- Supports initial and dynamic spawning, respawn timers, and custom respawn conditions.
- Uses object pooling for efficient networked instantiation and despawning.

---

## 2. Key Features

- **Flexible Spawn Types**: Linear, Random, and Weighted spawn selection.
- **Custom Respawn Conditions**: Supports both OR and AND logic for respawn conditions via `BaseRespawnCondition`.
- **Bounding Box & Randomization**: Can spawn objects at random positions within a defined bounding box.
- **Pooling & Performance**: Uses FishNet's object pooling for efficient networked spawning.
- **Editor Visualization**: Draws gizmos in the Unity Editor to visualize spawn areas.

---

## 3. Basic Usage

### Setting Up a Spawner
- Attach `ObjectSpawner` to a GameObject with a `NetworkObject`.
- Configure the `Spawnables` list with prefabs and settings.
- Set `MaxSpawnCount`, `InitialSpawnCount`, and respawn timing as needed.
- Optionally, add custom `BaseRespawnCondition` scripts for advanced respawn logic.

### Example: Spawning Objects
```csharp
// Spawns a new object (called automatically by the spawner)
objectSpawner.SpawnObject();

// Despawns an object and schedules its respawn
objectSpawner.Despawn(spawnableInstance);
```

---

## 4. Respawn Logic & Conditions

- **OR Conditions**: If any condition in `OrConditions` returns true, respawn is allowed.
- **AND Conditions**: All conditions in `TrueConditions` must return true for respawn.
- **Timers**: Each spawnable has a respawn timer, managed in `SpawnableRespawnTimers`.
- **Randomization**: Respawn time and position can be randomized for natural gameplay.

---

## 5. Best Practices

- Use object pooling for all networked objects to maximize performance.
- Visualize and adjust the bounding box in the Unity Editor for precise spawn control.
- Implement custom `BaseRespawnCondition` scripts for advanced gameplay logic (e.g., only respawn at night).
- Keep `MaxSpawnCount` and `InitialSpawnCount` balanced for your scene's needs.
- Use weighted spawn types for rare/legendary spawns.