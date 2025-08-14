# WorldSceneDetails Tutorial

## Introduction

The `WorldSceneDetails` class in FishMMO-Unity is a serializable data structure that encapsulates configuration details for a game scene. It provides a flexible way to define client limits, transition visuals, spawn and respawn positions, teleporters, and scene boundaries, supporting both design-time and runtime scene management.

---

## Features

- **Client Limit:** Set the maximum number of clients allowed in the scene (`MaxClients`).
- **Scene Transition Visuals:** Assign a transition image (`SceneTransitionImage`) to display when entering the scene.
- **Spawn Positions:** Define initial spawn positions for characters entering the scene (`InitialSpawnPositions`).
- **Respawn Positions:** Specify respawn locations for characters after death or re-entry (`RespawnPositions`).
- **Teleporters:** Map teleporter IDs to their details for fast travel or scene navigation (`Teleporters`).
- **Boundaries:** Define the playable area of the scene using boundary definitions (`Boundaries`).

---

## Usage

### Basic Setup
- Create and configure a `WorldSceneDetails` instance for each scene in your MMO.
- Set the `MaxClients` and `SceneTransitionImage` as needed.
- Populate the dictionaries for spawn positions, respawn positions, teleporters, and boundaries:
  - `InitialSpawnPositions`: Map character types or entry points to spawn locations.
  - `RespawnPositions`: Map respawn events or checkpoints to positions.
  - `Teleporters`: Define teleporter IDs and their destination details.
  - `Boundaries`: Specify the limits of the playable area.

---

### Integration
- Use `WorldSceneDetails` in conjunction with scene management systems to:
  - Enforce client limits.
  - Display transition visuals.
  - Place characters at correct spawn/respawn points.
  - Enable teleportation and enforce scene boundaries.

---

### Customization
- Extend the dictionaries or add new fields to support additional scene-specific data as needed.
- Integrate with editor tools or custom inspectors for designer-friendly configuration.

---

## Best Practices

- Keep spawn and respawn positions organized and well-documented for each scene.
- Use unique teleporter IDs and clear boundary definitions to avoid navigation issues.
- Validate all dictionary entries at runtime to prevent missing or invalid data.