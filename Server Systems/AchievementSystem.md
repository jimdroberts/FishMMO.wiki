# AchievementSystem Tutorial

## Introduction

`AchievementSystem` is a server-side component in FishMMO-Unity responsible for managing player achievements, handling updates and completions, and distributing rewards. It listens for achievement events, updates the database, and broadcasts changes and rewards to the player client. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing achievement logic in your MMO server.

---

## Features

- Subscribes to achievement update and completion events
- Updates and broadcasts achievement progress to clients
- Handles achievement completion, including rewards (abilities, items, events)
- Updates the database with new abilities, items, and achievement progress
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `AchievementSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it subscribes to `IAchievementController.OnUpdateAchievement` and `IAchievementController.OnCompleteAchievement` events.
- On destruction (`Destroying()`), it unsubscribes from these events to prevent memory leaks.

---

### Achievement Flow
- When a character's achievement is updated, the system:
  1. Updates the database with the new achievement progress.
  2. Broadcasts the update to the player client.
- When an achievement is completed, the system:
  1. Processes and grants rewards (abilities, items, events) to the player.
  2. Updates the database and broadcasts new rewards to the client.

---

### Key Methods
- `InitializeOnce()`: Subscribes to achievement events.
- `Destroying()`: Unsubscribes from events for cleanup.
- `IAchievementController_OnUpdateAchievement(ICharacter, Achievement)`: Handles achievement progress updates and broadcasts to the client.
- `IAchievementController_HandleAchievementRewards(ICharacter, AchievementTemplate, AchievementTier)`: Handles achievement completion and reward distribution.
- `HandleAbilityRewards()`, `HandleAbilityEventRewards()`, `HandleItemRewards()`: Helper methods for processing and broadcasting rewards.

---

## Customization & Extension

- **Reward Types:** Extend reward logic to support new types (e.g., currencies, cosmetics).
- **Progression:** Add custom logic for achievement progression or tiering.
- **Events/Logging:** Add events or logs for achievement updates and completions.

---

## Best Practices

- Always update the database and broadcast changes to keep client and server in sync.
- Unsubscribe from events on destruction to avoid memory leaks.
- Test achievement updates and rewards with various edge cases (full inventory, duplicate rewards, etc.).