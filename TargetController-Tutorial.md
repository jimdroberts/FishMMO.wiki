# TargetController Tutorial

## Introduction

`TargetController` is a component in FishMMO-Unity that manages targeting logic for a character. It handles raycasting, target selection, and provides events for UI and gameplay systems to react to target changes in real time.

---

## 1. What is TargetController?

- Inherits from `CharacterBehaviour` and implements `ITargetController`.
- Manages the process of selecting and updating a target (e.g., another player, NPC, or object) based on raycasts from the camera or character.
- Exposes events for when the target changes, is updated, or is cleared.
- Designed to be used by both client and server logic (with conditional compilation).

---

## 2. Key Features

- **Raycast Targeting**: Uses raycasts from the camera (or character) to select targets within a configurable distance and layer mask.
- **Event-Driven**: Provides events for target change, update, and clear, making it easy to connect to UI and gameplay systems.
- **TargetInfo Struct**: Stores information about the current and previous targets, including the transform and hit point.
- **Update Rate**: Configurable update rate for target checks to balance responsiveness and performance.

---

## 3. Basic Usage

### Subscribing to Target Events
```csharp
// Subscribe to target events
controller.OnChangeTarget += target => { /* Update UI, highlight, etc. */ };
controller.OnUpdateTarget += target => { /* Update target info */ };
controller.OnClearTarget += target => { /* Remove highlight */ };
```

### Accessing Target Information
```csharp
// Get the current target
Transform target = controller.Current.Target;
// Get the last target
Transform lastTarget = controller.Last.Target;
```

---

## 4. Targeting Logic

- The controller performs a raycast from the camera (or character) each update tick.
- If a valid target is hit, it updates the `Current` target and fires the appropriate events.
- If the ray hits the character itself, it continues the ray to find the next valid target.
- If no target is found, the target is cleared and the clear event is fired.
- The targeting system is highly customizable via the `LayerMask`, `MAX_TARGET_DISTANCE`, and `TARGET_UPDATE_RATE` constants.

---

## 5. Best Practices

- Use the provided events to keep your UI and gameplay logic decoupled from the targeting system.
- Adjust the `LayerMask` to control what can be targeted (e.g., only enemies, interactables, etc.).
- Tune `MAX_TARGET_DISTANCE` and `TARGET_UPDATE_RATE` for your game's needs.
- Extend or override methods for custom targeting logic (e.g., tab targeting, group selection).