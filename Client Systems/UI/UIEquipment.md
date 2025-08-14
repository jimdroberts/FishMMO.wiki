# UIEquipment Tutorial

## Introduction

`UIEquipment` is a Unity UI component that manages the display and interaction of player equipment and attributes in the FishMMO-Unity client. It dynamically creates, updates, and organizes equipment slots and attribute displays, and integrates with the character's equipment and attribute controllers. This tutorial explains its features, usage, extension points, and best practices for customizing the equipment UI.

---

## Features

- Dynamically displays all equipment slots and their contents
- Updates item icons and stack amounts in real time
- Displays categorized character attributes (Resource, Damage, Resistance, Core)
- Integrates with the character's equipment and attribute controllers for updates
- Supports 3D equipment preview camera integration
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIEquipment` to your equipment panel in the Unity UI.
- On starting (`OnStarting`), initializes equipment buttons and their slot references.
- On client set/unset, the UI is updated as the character changes.
- On character set (`OnPostSetCharacter`), initializes equipment buttons and attribute labels, and subscribes to slot/attribute update events.
- On character unset (`OnPreSetCharacter`), unsubscribes from slot update events.
- On destroying (`OnDestroying`), cleans up all attribute labels and category labels.

---

### User Interaction
- **Equipment Slots:** Each slot is represented by a `UIEquipmentButton` showing the item icon and stack amount.
- **Attribute Display:** Attributes are grouped by category and updated in real time.
- **3D Preview:** Optionally integrates with a camera for 3D equipment preview.

---

### Key Methods
- `OnStarting()` / `OnDestroying()`: Initialize and clean up equipment buttons and attribute labels.
- `OnPostSetCharacter()` / `OnPreSetCharacter()`: Subscribe/unsubscribe to equipment and attribute update events.
- `OnEquipmentSlotUpdated(IItemContainer, Item, int)`: Updates the display for a specific equipment slot.
- `OnAttributeUpdated(CharacterAttribute)`: Updates the display for a specific attribute.
- `SetEquipmentViewCamera(Camera)`: Sets the camera for 3D preview.
- `DestroyAttributes()`: Removes all attribute and category labels from the UI.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Slot Logic:** Extend `UIEquipmentButton` to support new interactions or visual effects.
- **Attribute Categories:** Add or modify attribute categories as needed.
- **3D Preview:** Integrate or enhance the equipment preview camera.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep equipment and attribute UI logic modular for easier maintenance and extension.
- Test with various equipment and attribute combinations and edge cases (empty slots, many attributes, etc.).