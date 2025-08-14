# UIReferenceButton Tutorial

## Introduction

`UIReferenceButton` is an advanced Unity UI button component used throughout FishMMO-Unity for inventory, equipment, bank, and ability slots. It extends Unity's `Button` class, providing built-in support for referencing game data, displaying icons and stack/cooldown info, and showing tooltips for items or abilities. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing reference buttons in your UI.

---

## Features

- Supports multiple reference types: Inventory, Equipment, Bank, Ability, and more
- Displays icons, stack/amount, and cooldown text
- Shows tooltips for referenced items or abilities on hover
- Handles left and right click events for custom logic
- Cleans up tooltips and UI state automatically

## Usage

### Initialization
- Add `UIReferenceButton` to your UI prefab or scene for inventory, equipment, or ability slots.
- Assign the `Icon`, `DefaultIconSprite`, `CooldownText`, and `AmountText` fields in the Inspector.
- Set the `Type` and `ReferenceID` at runtime to link the button to a specific item, equipment, bank slot, or ability.
- Assign the `Character` property to the current player character for data lookups.

---

### User Interaction
- **Tooltip:** Hovering over the button shows a tooltip for the referenced item or ability.
- **Left/Right Click:** Override `OnLeftClick()` and `OnRightClick()` in a subclass to implement custom click behavior (e.g., use, equip, move, or inspect).
- **Pointer Events:** Handles pointer enter/exit/click to manage tooltips and click logic.

---

### Key Methods
- `ShowTooltip(long referenceID)`: Displays the correct tooltip based on the button's type and reference ID.
- `ClearTooltip()`: Hides any active tooltip.
- `Clear()`: Resets the button state, icon, and text, and hides the tooltip.
- `OnPointerClick(PointerEventData)`: Invokes left or right click logic.

---

## Customization & Extension

- **Subclassing:** Inherit from `UIReferenceButton` to implement custom click or drag-and-drop logic for your UI.
- **UI Styling:** Customize the icon, text, and layout to match your game's theme.
- **Reference Types:** Extend `ReferenceButtonType` enum and add new logic to `ShowTooltip` for additional reference types.

---

## Best Practices

- Always call `Clear()` when reusing or resetting buttons in a pool.
- Ensure `Character` is set before showing tooltips or handling clicks.
- Use UnityEvents or custom events to decouple button logic from UI containers.
- Test with all reference types and edge cases (empty, invalid, or missing data).