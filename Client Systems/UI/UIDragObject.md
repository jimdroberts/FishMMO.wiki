# UIDragObject Tutorial

## Introduction

`UIDragObject` is a Unity UI component in FishMMO-Unity that manages the visual feedback and logic for dragging UI elements, such as items or skills, within the game's interface. It handles the display of the dragged icon, tracks the reference data, and manages drop logic for inventory and other draggable objects. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing drag-and-drop UI in your project.

---

## Features

- Displays a draggable icon that follows the mouse cursor
- Tracks reference ID and type for the dragged object (e.g., inventory, skill)
- Handles drop logic, including raycasting for item drops
- Supports custom layer masks and drop distances
- Provides methods to set and clear drag state

## Usage

### Initialization
- Attach `UIDragObject` to a UI GameObject in your Canvas dedicated to drag-and-drop visuals.
- Assign the `Icon` field in the Inspector to the image used for the drag icon.
- Set the `LayerMask` and `DropDistance` as needed for your game's drop logic.

---

### Dragging Logic
- Use `SetReference(Sprite, long, ReferenceButtonType)` to start a drag operation, setting the icon, reference ID, and type.
- The drag icon will follow the mouse cursor while visible.
- On left mouse click outside the UI, the component will attempt to drop the item (if inventory type) using a raycast, then clear the drag state.
- Call `Clear()` to reset and hide the drag object when the drag operation ends or is cancelled.

---

### Key Methods
- `Update()`: Handles drag visuals, drop logic, and follows the mouse cursor.
- `SetReference(Sprite, long, ReferenceButtonType)`: Initializes the drag operation.
- `Clear()`: Resets and hides the drag object.

---

## Customization & Extension

- **Drop Logic:** Extend the drop logic in `Update()` to support additional types or custom behaviors.
- **Visual Feedback:** Add effects, animations, or sounds for drag start, drag over, and drop events.
- **UI Integration:** Integrate with other UI systems for more complex drag-and-drop workflows (e.g., skill bars, equipment slots).

---

## Best Practices

- Always call `Clear()` when a drag operation ends to prevent stale state.
- Use appropriate layer masks and drop distances for your game's world and UI layout.
- Test drag-and-drop with all supported types and edge cases (invalid drops, UI overlap, etc.).