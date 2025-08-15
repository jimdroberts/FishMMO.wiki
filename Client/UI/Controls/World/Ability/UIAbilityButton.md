## Description
A UI button component for displaying and interacting with abilities in the FishMMO client. Handles left-click interactions for drag-and-drop, displays ability descriptions, and provides methods for clearing and showing tooltips.

---

## API Access

### Fields
- **public TMP_Text DescriptionLabel**

	*The label displaying the ability description.*

### Methods
- **public override void OnLeftClick()**

	*Handles left-click interactions for the ability button, including drag-and-drop logic. Sets the drag reference if the ability is known, or clears the drag object if already visible.*

- **public override void ShowTooltip(long referenceID)**

	*Shows the tooltip for the ability button. (No implementation)*

- **public override void Clear()**

	*Clears the ability button UI, resetting icon, text, and description fields.*

---

## Basic Usage

### Setup
1. Attach `UIAbilityButton` to an ability button UI GameObject in the Unity Editor.
2. Assign the `DescriptionLabel` field in the Inspector if needed.
3. Integrate with the `UIManager` and `UIDragObject` for drag-and-drop functionality.

### Example
```csharp
// Example usage in a MonoBehaviour
public UIAbilityButton abilityButton;

void Start() {
    // Set up the button as needed
}

// On left click
abilityButton.OnLeftClick();

// To clear the button
abilityButton.Clear();
```

---

## Best Practices

- Always assign the `DescriptionLabel` in the Inspector to display ability descriptions.
- Integrate with the drag-and-drop system for interactive UI.
- Use the `Clear()` method to reset the button state when needed.
- Override `ShowTooltip` in derived classes if tooltip functionality is required.
