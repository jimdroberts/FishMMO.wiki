# UIBuff Tutorial

## Introduction

`UIBuff` is a Unity UI component that manages the display and interaction of buffs in the FishMMO-Unity client. It dynamically creates, updates, and removes buff UI elements as the player's buffs change, and integrates with the character's buff controller. This tutorial explains its features, usage, extension points, and best practices for customizing the buff UI.

---

## Features

- Dynamically displays all active buffs (excluding debuffs) as UI elements
- Updates buff durations in real time
- Integrates with the character's buff controller for add/remove/update events
- Allows for custom click actions on buff UI (e.g., remove, debug)
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIBuff` to your buff panel in the Unity UI.
- On starting (`OnStarting`), subscribes to buff-related events.
- On destroying (`OnDestroying`), unsubscribes from events and clears all buffs.

---

### User Interaction
- **Buff Display:** Each buff is represented by a `UIBuffGroup` with icon, name, and duration slider.
- **Dynamic Updates:** Buffs are added, updated, or removed in real time as the player's state changes.
- **Click Actions:** Left-clicking a buff can be used for debugging or removal (customizable).

---

### Key Methods
- `OnStarting()` / `OnDestroying()`: Manage event subscriptions and cleanup.
- `BuffController_OnAddBuff(Buff)`: Adds a new buff UI element.
- `BuffController_OnRemoveBuff(Buff)`: Removes a buff UI element.
- `BuffController_OnSubtractTime(Buff)`: Updates the duration slider for a buff.
- `ClearAllBuffs()`: Removes all buff UI elements.
- `Buff_OnLeftClick(int, object[])`: Handles left-click actions on buffs.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Buff Logic:** Extend `UIBuffGroup` to support new interactions or visual effects.
- **Debuff Handling:** Add support for debuffs or other status effects as needed.
- **Tooltip Enhancements:** Add more detailed tooltips or effects for buffs.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep buff UI logic modular for easier maintenance and extension.
- Test with various buff counts and edge cases (no buffs, many buffs, etc.).