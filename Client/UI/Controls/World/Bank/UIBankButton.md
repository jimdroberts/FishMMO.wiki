## Description
A UI button component for displaying and interacting with bank slots in the FishMMO client. Handles left-click interactions for swapping items, unequipping equipment, and drag-and-drop operations. Integrates with the bank controller and network system to update the bank inventory.

---

## API Access

### Methods
- **public override void OnLeftClick()**

	*Handles left-click interactions for the bank button, including swapping items, unequipping equipment, and drag-and-drop logic. Broadcasts swap and unequip events to the server as needed.*

- **public override void Clear()**

	*Clears the bank button UI, resetting icon and text fields.*

---

## Basic Usage

### Setup
1. Attach `UIBankButton` to a bank slot button UI GameObject in the Unity Editor.
2. Integrate with the `UIManager`, `UIDragObject`, and bank controller for drag-and-drop and inventory management.

### Example
```csharp
// Example usage in a MonoBehaviour
public UIBankButton bankButton;

void Start() {
    // Set up the button as needed
}

// On left click
bankButton.OnLeftClick();

// To clear the button
bankButton.Clear();
```

---

## Best Practices

- Integrate with the drag-and-drop system for interactive UI.
- Use the `Clear()` method to reset the button state when needed.
- Validate slot indices and inventory types before broadcasting events.
- Ensure proper event handling for swapping and unequipping items.
