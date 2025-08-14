# UIAchievements Tutorial

## Introduction

`UIAchievements` is a Unity UI component that manages the achievements interface in the FishMMO-Unity client. It displays achievement categories and individual achievements, updates progress in real time, and integrates with the character's achievement controller. This tutorial explains its features, usage, extension points, and best practices for customizing the achievements UI.

---

## Features

- Dynamically displays achievement categories and achievements
- Updates achievement progress and values in real time
- Integrates with the character's achievement controller for updates
- Supports category-based filtering of achievements
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIAchievements` to your achievements panel in the Unity UI.
- On starting (`OnStarting`), subscribes to character and local client events.
- On character set (`OnPostSetCharacter`), subscribes to achievement controller events for updates.
- On character unset (`OnPreUnsetCharacter`), unsubscribes from events.

---

### User Interaction
- **Achievement Categories:** Users can switch between categories using category buttons.
- **Achievements:** Each achievement is represented by a description UI with icon, progress, and value.
- **Dynamic Updates:** Achievements are added/updated in real time as the character progresses.

---

### Key Methods
- `OnStarting()` / `OnDestroying()`: Manage event subscriptions and cleanup.
- `OnPostSetCharacter()` / `OnPreUnsetCharacter()`: Subscribe/unsubscribe to achievement controller events.
- `AchievementController_OnUpdateAchievement(ICharacter, Achievement)`: Add or update achievement UI.
- `ClearAll()`: Removes all achievement UI elements.
- `Category_OnClick(AchievementCategory)`: Switches between achievement categories.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Achievement Details:** Extend `UIAchievementDescription` to show more info (e.g., rewards, tiers).
- **Category Logic:** Add new categories or change how achievements are grouped.
- **Progress Display:** Enhance progress bars or add animations for better feedback.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep achievement UI logic modular for easier maintenance and extension.
- Test with various achievement counts and edge cases (no achievements, many achievements, etc.).
- Use category filtering to keep the UI organized and user-friendly.