# UIBank Tutorial

## Introduction

`UIBank` is a Unity UI component that manages the bank inventory interface in the FishMMO-Unity client. It displays the player's bank slots, updates item displays in real time, and integrates with the character's bank controller. This tutorial explains its features, usage, extension points, and best practices for customizing the bank UI.

---

## Features

- Dynamically displays all bank slots and their contents
- Updates item icons and stack amounts in real time
- Integrates with the character's bank controller for updates
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIBank` to your bank panel in the Unity UI.
- On client set (`OnClientSet`), registers for banker broadcasts.
- On client unset (`OnClientUnset`), unregisters from broadcasts.
- On character set (`OnPostSetCharacter`), initializes bank slot buttons and subscribes to slot update events.
- On character unset (`OnPreSetCharacter`), unsubscribes from slot update events.
- On destroying (`OnDestroying`), cleans up all bank slot buttons.

---

### User Interaction
- **Bank Slots:** Each slot is represented by a `UIBankButton` showing the item icon and stack amount.
- **Dynamic Updates:** Slots update in real time as items are added, removed, or changed.

---

### Key Methods
- `OnClientSet()` / `OnClientUnset()`: Register/unregister for banker broadcasts.
- `OnPostSetCharacter()` / `OnPreSetCharacter()`: Subscribe/unsubscribe to bank slot update events.
- `OnBankSlotUpdated(IItemContainer, Item, int)`: Updates the display for a specific bank slot.
- `DestroySlots()`: Removes all bank slot buttons from the UI.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Slot Logic:** Extend `UIBankButton` to support new interactions or visual effects.
- **Additional Features:** Add sorting, filtering, or search functionality for large banks.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep bank slot logic modular for easier maintenance and extension.
- Test with various bank sizes and edge cases (empty slots, full bank, etc.).