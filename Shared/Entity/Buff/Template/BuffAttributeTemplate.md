## Description
Represents a single attribute modification applied by a buff, including the value and target attribute template. Used to define how buffs affect character attributes in the FishMMO system.

---

## API Access

### Fields
- **public int Value**

	*The value to add (or subtract) from the target attribute when the buff is applied.*

- **public CharacterAttributeTemplate Template**

	*The character attribute template that this buff will modify.*

---

## Basic Usage

### Setup
1. Create a BuffAttributeTemplate instance and assign the Value and Template fields.
2. Use BuffAttributeTemplate objects in buff templates to define attribute modifications.

### Example
```csharp
// Example 1: Creating a BuffAttributeTemplate
BuffAttributeTemplate buffAttr = new BuffAttributeTemplate {
    Value = 10,
    Template = someAttributeTemplate
};

// Example 2: Using in a buff template
attributeBuffTemplate.BonusAttributes.Add(buffAttr);
```
---

## Best Practices

- Always assign a valid CharacterAttributeTemplate to the Template field.
- Use positive or negative values in Value to increase or decrease attributes.
- Use BuffAttributeTemplate objects to modularly define buff effects.
