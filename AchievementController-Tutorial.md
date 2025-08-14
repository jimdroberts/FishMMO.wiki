# AchievementController Tutorial

## Introduction

`AchievementController` is a component in FishMMO-Unity that manages a character's achievements, including progress tracking, tier advancement, and event handling. It provides a robust system for awarding, updating, and synchronizing achievements between the server and clients.

---

## 1. What is AchievementController?

- Inherits from `CharacterBehaviour` and implements `IAchievementController`.
- Tracks all achievements for a character using a dictionary keyed by template ID.
- Handles progress, tier, and value updates for each achievement.
- Integrates with the network to synchronize achievement state between server and client.

---

## 2. Key Features

- **Progress Tracking**: Maintains current value and tier for each achievement.
- **Tier Advancement**: Automatically advances achievement tiers and triggers rewards/events when thresholds are reached.
- **Network Synchronization**: Listens for server broadcasts to update achievements on the client.
- **Event-Driven**: Exposes events for UI updates and achievement completion, making it easy to connect to other systems.

---

## 3. Basic Usage

### Adding AchievementController to a Character
- Attach `AchievementController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Incrementing Achievement Progress
```csharp
// Example: Increment an achievement's progress
achievementController.Increment(template, amount);
```

### Listening for Achievement Events
```csharp
IAchievementController.OnUpdateAchievement += (character, achievement) => { /* Update UI */ };
IAchievementController.OnCompleteAchievement += (character, template, tier) => { /* Show reward */ };
```

---

## 4. Client/Server Synchronization

- **Broadcasts**: On the client, registers for achievement update broadcasts from the server.
- **State Reset**: Clears all achievements on character reset or respawn.
- **Ownership**: Only the owning client receives and processes achievement updates.

---

## 5. Extending AchievementController

- Override virtual methods to add custom logic for achievement updates or completion.
- Use the provided events to connect achievements to UI, notifications, or reward systems.
- Add new achievement types or logic by extending the achievement data structures and handling them in your derived class.

---

## 6. Best Practices

- Use template IDs to uniquely identify each achievement.
- Always clear/reset achievement state on character respawn or reset.
- Use events to keep UI and gameplay logic decoupled from the core achievement system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.