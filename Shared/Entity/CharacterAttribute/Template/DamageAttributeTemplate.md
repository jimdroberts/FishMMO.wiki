## Description
ScriptableObject template for a damage attribute (e.g., Fire, Ice, Physical damage). Inherits from CharacterAttributeTemplate and adds resistance and display color fields for the FishMMO system.

---

## API Access

### Fields
- **public ResistanceAttributeTemplate Resistance**

	*The resistance attribute template associated with this damage type (e.g., FireResistance for FireDamage). Used to determine how much of this damage type is mitigated.*

- **public Color DisplayColor**

	*The color used to represent this damage type in the UI (e.g., red for fire, blue for ice).*

---

## Basic Usage

### Setup
1. Create a DamageAttributeTemplate ScriptableObject via the Unity editor (Assets > Create > FishMMO > Character > Attribute > Damage Attribute).
2. Assign the Resistance and DisplayColor fields in the Inspector as needed.
3. Use the template to define damage types for abilities, items, or effects.

### Example
```csharp
// Example 1: Accessing damage attribute information
Color color = damageAttributeTemplate.DisplayColor;
ResistanceAttributeTemplate resistance = damageAttributeTemplate.Resistance;

// Example 2: Using in damage calculations
float mitigated = CalculateMitigatedDamage(damage, resistance);
```
---

## Best Practices

- Assign a unique ResistanceAttributeTemplate for each damage type to enable proper mitigation.
- Use distinct DisplayColor values for clear UI feedback.
- Inherit from CharacterAttributeTemplate to leverage shared attribute logic.
- Use ScriptableObjects for easy data management and editor integration.
