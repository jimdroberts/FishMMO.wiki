# UIAbilityCraft Tutorial

## Introduction

`UIAbilityCraft` is a Unity UI component that manages the ability crafting interface in the FishMMO-Unity client. It allows players to combine base abilities and ability events to craft new abilities, handles UI interactions for selecting and clearing ability components, and coordinates crafting requests with the server. This tutorial explains its features, usage, extension points, and best practices for customizing the ability crafting workflow.

---

## Features

- Allows players to craft new abilities by combining a base ability with multiple ability events
- Dynamically creates and manages event slots for ability customization
- Displays ability descriptions and total crafting cost
- Integrates with the character's ability and attribute controllers
- Handles server broadcasts for ability crafting
- Provides UI feedback for selection, clearing, and crafting actions

## Usage

### Initialization
- Attach `UIAbilityCraft` to your ability crafting panel in the Unity UI.
- On client set (`OnClientSet`), registers for ability crafting broadcasts.
- On client unset (`OnClientUnset`), unregisters from broadcasts.
- On starting (`OnStarting`), subscribes to main entry button events for selecting and clearing base abilities.
- On destroying (`OnDestroying`), unsubscribes from events and clears event slots.

---

### User Interaction
- **Base Ability Selection:** Left-click the main entry to select a base ability from known abilities. Right-click to clear the selection.
- **Event Slots:** Dynamically created based on the selected base ability. Left-click an event slot to select an ability event. Right-click to clear the slot.
- **Ability Description & Cost:** Updates in real time as abilities and events are selected or cleared.
- **Crafting:** Click the craft button to validate currency and send a crafting request to the server.

---

### Key Methods
- `OnClientSet()` / `OnClientUnset()`: Register/unregister for ability crafting broadcasts.
- `OnStarting()` / `OnDestroying()`: Subscribe/unsubscribe to main entry events and clear slots.
- `MainEntry_OnLeftClick()` / `MainEntry_OnRightClick()`: Select or clear the base ability.
- `EventEntry_OnLeftClick()` / `EventEntry_OnRightClick()`: Select or clear an ability event slot.
- `SetEventSlots(int)`: Dynamically creates event slots for ability customization.
- `UpdateMainDescription()`: Updates the ability description and crafting cost.
- `OnCraft()`: Validates and sends the crafting request to the server.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Event Slot Logic:** Adjust the maximum number of event slots or add new types of ability components.
- **Tooltips:** Enhance tooltips with more detailed information or visuals.
- **Currency Types:** Support multiple currencies or add new validation logic for crafting costs.

---

## Best Practices

- Always unsubscribe from events and clear UI on panel close or character change.
- Validate all crafting requirements before sending requests to the server.
- Keep UI logic modular for easier maintenance and extension.
- Test with various ability and event combinations to ensure a smooth user experience.