# UIHotkeyBar Tutorial

## Introduction

`UIHotkeyBar` is a Unity UI component that manages the player's hotkey bar in the FishMMO-Unity client. It displays hotkey slots, updates their contents in real time, and integrates with the character's inventory, equipment, and ability controllers. This tutorial explains its features, usage, extension points, and best practices for customizing the hotkey bar UI.

---

## Features

- Dynamically displays all hotkey slots and their contents
- Supports hotkeys for inventory items, equipment, and abilities
- Integrates with the character's controllers for real-time updates
- Handles network broadcasts for hotkey changes
- Automatically creates and destroys UI elements as needed
- Processes input to activate hotkeys
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIHotkeyBar` to your hotkey bar panel in the Unity UI.
- On starting (`OnStarting`), adds hotkey slots based on configuration.
- On client set (`OnClientSet`), registers for hotkey broadcast events.
- On client unset (`OnClientUnset`), unregisters from hotkey broadcast events.
- On character set (`OnPostSetCharacter`), assigns the character to all hotkey buttons.

---

### User Interaction
- **Hotkey Slots:** Each slot is represented by a `UIHotkeyGroup` with a button and label.
- **Dynamic Updates:** Slots update in real time as items or abilities change.
- **Input Activation:** Pressing the mapped key or mouse button activates the hotkey.

---

### Key Methods
- `OnStarting()` / `OnDestroying()`: Initialize and clean up hotkey slots.
- `OnClientSet()` / `OnClientUnset()`: Register/unregister for hotkey broadcast events.
- `OnPostSetCharacter()`: Assigns the character to all hotkey buttons.
- `OnClientHotkeySetBroadcastReceived(...)`: Handles single hotkey updates from the server.
- `OnClientHotkeySetMultipleBroadcastReceived(...)`: Handles multiple hotkey updates from the server.
- `ValidateHotkeys()`: Ensures hotkey slots are valid and up to date.
- `UpdateInput()`: Processes input and activates hotkeys.
- `AddHotkeys(int)`: Adds hotkey slots to the bar.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Slot Logic:** Extend `UIHotkeyGroup` or `UIHotkeyButton` to support new interactions or visual effects.
- **Key Mapping:** Adjust or expand key mappings for additional hotkeys.
- **Additional Features:** Add drag-and-drop, tooltips, or cooldown indicators.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep hotkey bar logic modular for easier maintenance and extension.
- Test with various hotkey counts and edge cases (empty slots, rapid changes, etc.).