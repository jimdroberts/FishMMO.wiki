## Description
Represents an attribute for an NPC, with options for scaling, randomization, and value range. Used to define how an NPC's attribute is calculated and applied from a template.

---

## API Access

### Fields
- **public bool IsScalar**

	*If true, the attribute value is scaled from the standard attribute value; otherwise, it is simply added.*

- **public bool IsRandom**

	*If true, the attribute value will be randomly chosen within the min/max range; otherwise, the maximum value is used.*

- **public int Min**

	*The minimum value for the attribute (used if IsRandom is true).* 

- **public int Max**

	*The maximum value for the attribute.*

- **public CharacterAttributeTemplate Template**

	*The template that defines the type and base value of this attribute.*

### Methods
- **public NPCAttribute(bool isScalar, bool isRandom, int min, int max, CharacterAttributeTemplate template)**

	*Constructs a new NPCAttribute with the specified scaling, randomization, range, and template.*
    *Parameters:*
    - `isScalar` (bool): Whether the value is scaled from the template.
    - `isRandom` (bool): Whether the value is randomized between min and max.
    - `min` (int): Minimum value for the attribute.
    - `max` (int): Maximum value for the attribute.
    - `template` (CharacterAttributeTemplate): The attribute template to use.*

---

## Basic Usage

### Setup
1. Create an instance of `NPCAttribute` by specifying whether it is scalar, random, its min/max values, and the attribute template.
2. Assign the attribute to an NPC or use it in attribute calculation logic.

### Example
```csharp
// Example 1: Creating an NPCAttribute
var template = new CharacterAttributeTemplate();
var npcAttribute = new NPCAttribute(true, false, 10, 20, template);
```

---

## Best Practices

- Use `IsScalar` to control whether the attribute value is multiplied or added to the base value.
- Set `IsRandom` to true for varied NPC stats, or false for fixed values.
- Always provide a valid `CharacterAttributeTemplate` for consistent attribute definitions.
- Use appropriate min/max values to ensure balanced attribute ranges for NPCs.
