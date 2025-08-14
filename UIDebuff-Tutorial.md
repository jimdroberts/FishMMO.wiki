# UIDebuff Tutorial

## Introduction

`UIDebuff` is a Unity UI component that manages the display and interaction of debuffs in the FishMMO-Unity client. It dynamically creates, updates, and removes debuff UI elements as the player's debuffs change, and integrates with the character's buff controller. This tutorial explains its features, usage, extension points, and best practices for customizing the debuff UI.

---

## Features

- Dynamically displays all active debuffs as UI elements
- Updates debuff durations in real time
- Integrates with the character's buff controller for add/remove/update events
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIDebuff` to your debuff panel in the Unity UI.
- On starting (`OnStarting`), subscribes to debuff-related events.
- On destroying (`OnDestroying`), unsubscribes from events and clears all debuffs.

---

### User Interaction
- **Debuff Display:** Each debuff is represented by a `UIBuffGroup` with icon, name, and duration slider.
- **Dynamic Updates:** Debuffs are added, updated, or removed in real time as the player's state changes.

---

### Key Methods
- `OnStarting()` / `OnDestroying()`: Manage event subscriptions and cleanup.
- `BuffController_OnAddDebuff(Buff)`: Adds a new debuff UI element.
- `BuffController_OnRemoveDebuff(Buff)`: Removes a debuff UI element.
- `BuffController_OnSubtractTime(Buff)`: Updates the duration slider for a debuff.
- `ClearAllDebuffs()`: Removes all debuff UI elements.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Debuff Logic:** Extend `UIBuffGroup` to support new interactions or visual effects.
- **Tooltip Enhancements:** Add more detailed tooltips or effects for debuffs.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep debuff UI logic modular for easier maintenance and extension.
- Test with various debuff counts and edge cases (no debuffs, many debuffs, etc.).