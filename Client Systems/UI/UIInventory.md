# UIInventory Tutorial

## Introduction

`UIInventory` is a Unity UI component that manages the player's inventory interface in the FishMMO-Unity client. It displays inventory slots, updates item displays in real time, and integrates with the character's inventory controller. This tutorial explains its features, usage, extension points, and best practices for customizing the inventory UI.

---

## Features

- Dynamically displays all inventory slots and their contents
- Updates item icons and stack amounts in real time
- Integrates with the character's inventory controller for updates
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIInventory` to your inventory panel in the Unity UI.
- On character set (`OnPostSetCharacter`), initializes inventory slot buttons and subscribes to slot update events.
- On character unset (`OnPreSetCharacter`), unsubscribes from slot update events.
- On destroying (`OnDestroying`), cleans up all inventory slot buttons.

---

### User Interaction
- **Inventory Slots:** Each slot is represented by a `UIInventoryButton` showing the item icon and stack amount.
- **Dynamic Updates:** Slots update in real time as items are added, removed, or changed.

---

### Key Methods
- `OnPostSetCharacter()` / `OnPreSetCharacter()`: Subscribe/unsubscribe to inventory slot update events.
- `OnInventorySlotUpdated(IItemContainer, Item, int)`: Updates the display for a specific inventory slot.
- `DestroySlots()`: Removes all inventory slot buttons from the UI.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Slot Logic:** Extend `UIInventoryButton` to support new interactions or visual effects.
- **Additional Features:** Add sorting, filtering, or search functionality for large inventories.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep inventory slot logic modular for easier maintenance and extension.
- Test with various inventory sizes and edge cases (empty slots, full inventory, etc.).