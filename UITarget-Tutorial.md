# UITarget Tutorial

## Introduction

`UITarget` is a Unity UI component in FishMMO-Unity that displays information about the player's current target, such as an enemy, NPC, interactable object, or teleporter. It shows the target's name, health, and can display overhead labels in the game world. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing the target UI in your project.

---

## Features

- Displays the target's name and health bar in the UI
- Dynamically colors the name based on faction relationships
- Shows current and maximum health values
- Supports interactables, characters, teleporters, and named scene objects
- Displays or updates overhead 3D labels for targets
- Handles target change, update, and clear events
- Cleans up event subscriptions and UI state on character change

## Usage

### Initialization
- Attach `UITarget` to your target UI panel in the Unity UI.
- Assign the `NameLabel` (TMP_Text), `HealthSlider` (Slider), and `HealthAttribute` (CharacterAttributeTemplate) fields in the Inspector.
- The component automatically subscribes to the player's target controller events when the character is set.

---

### Targeting Logic
- **On Target Change:** Updates the UI with the new target's name, color, and health. Shows the UI and updates overhead labels.
- **On Target Update:** Refreshes the UI and labels for the current target.
- **On Target Clear:** Hides the UI, disables overhead labels, and resets state.

---

### Key Methods
- `OnPostSetCharacter()`: Subscribes to target controller events.
- `OnPreUnsetCharacter()`: Unsubscribes from events and caches overhead labels.
- `TargetController_OnChangeTarget(Transform)`: Updates UI and labels for the new target.
- `TargetController_OnUpdateTarget(Transform)`: Refreshes UI for the current target.
- `TargetController_OnClearTarget(Transform)`: Hides UI and disables labels.
- `UpdateTargetLabel(Transform, ICharacter, IInteractable)`: Manages overhead 3D labels for the target.

---

## Customization & Extension

- **UI Styling:** Customize the name label, health bar, and layout to match your game's theme.
- **Overhead Labels:** Extend `UpdateTargetLabel` to add more info or effects to 3D labels.
- **Target Types:** Add logic for new target types (e.g., bosses, quest objects) as needed.

---

## Best Practices

- Always unsubscribe from target controller events on character change to prevent memory leaks.
- Test with all target types and edge cases (no target, invalid target, etc.).
- Use color coding and labels to provide clear feedback to players.