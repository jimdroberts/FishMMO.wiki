## Description
Represents a character resource attribute (e.g., health, mana, stamina) that can be consumed or regenerated. Extends CharacterAttribute to add current value tracking and resource-specific logic in the FishMMO system.

---

## API Access

### Fields
- **private float currentValue**

	*The current value of the resource (e.g., current health or mana).*

### Properties
- **public float CurrentValue { get; }**

	*Gets the current value of the resource.*

### Methods
- **public override string ToString()**

	*Returns a string representation of the resource attribute (e.g., "Health: 50/100").*

- **public CharacterResourceAttribute(int templateID, int initialValue, float currentValue, int modifier)**

	*Constructs a new CharacterResourceAttribute with the given template ID, initial value, current value, and modifier.*
    *templateID (int): The template ID for this resource attribute.*
    *initialValue (int): The initial base value.*
    *currentValue (float): The starting current value.*
    *modifier (int): The initial modifier value.*

- **public void AddToCurrentValue(float value)**

	*Adds the specified value to the current resource value, clamping to the maximum (FinalValue). Triggers attribute update if the value changes.*
    *value (float): Amount to add to the current value.*

- **public void SetCurrentValue(float value, bool updateInternal = true)**

	*Sets the current resource value directly. Optionally triggers attribute update.*
    *value (float): The new current value.*
    *updateInternal (bool): If true, triggers attribute update event.*

- **public void Consume(float amount)**

	*Consumes the specified amount from the current resource value, clamping to zero. Triggers attribute update event.*
    *amount (float): Amount to consume.*

- **public void Gain(float amount)**

	*Gains the specified amount to the current resource value, clamping to the maximum (FinalValue). Triggers attribute update event.*
    *amount (float): Amount to gain.*

- **protected override void Internal_OnAttributeChanged(CharacterAttribute attribute)**

	*Called when the attribute is updated. Invokes base logic and event notification.*
    *attribute (CharacterAttribute): The attribute that was changed.*

---

## Basic Usage

### Setup
1. Create a CharacterResourceAttribute instance with a valid template ID, initial value, current value, and modifier.
2. Use AddToCurrentValue, Consume, and Gain to manage the resource value.
3. Use SetCurrentValue to directly set the resource value as needed.

### Example
```csharp
// Example 1: Consuming and gaining resource values
resourceAttribute.Consume(10);
resourceAttribute.Gain(5);

// Example 2: Setting the current value directly
resourceAttribute.SetCurrentValue(50);
```
---

## Best Practices

- Always clamp resource values to valid ranges (0 to FinalValue).
- Use attribute update events to trigger UI or gameplay updates.
- Extend CharacterAttribute for shared attribute logic and relationships.
