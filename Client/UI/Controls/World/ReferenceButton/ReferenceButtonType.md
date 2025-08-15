## Description
`ReferenceButtonType` is an enumeration that defines the types of reference buttons used in the FishMMO client UI. It is used to distinguish between different button functionalities such as inventory, equipment, bank, and ability buttons.

---

## API Access

### Fields
- **None = 0**

	*No reference type assigned.*

- **Inventory**

	*Reference to an inventory slot.*

- **Equipment**

	*Reference to an equipment slot.*

- **Bank**

	*Reference to a bank slot.*

- **Ability**

	*Reference to an ability.*

---

## Basic Usage

### Setup
1. Use `ReferenceButtonType` to specify the type of a reference button in UI scripts.
2. Assign the appropriate enum value based on the button's intended function (e.g., inventory, equipment, etc.).

### Example
```csharp
// Example: Assigning a ReferenceButtonType to a button
ReferenceButtonType buttonType = ReferenceButtonType.Inventory;
if (buttonType == ReferenceButtonType.Inventory)
{
    // Handle inventory button logic
}
```
---

## Best Practices

- Use the correct `ReferenceButtonType` value to ensure UI logic is clear and maintainable.
- Add new types to the enum as new button functionalities are introduced in the UI.