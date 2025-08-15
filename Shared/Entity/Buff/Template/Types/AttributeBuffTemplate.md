## Description
Buff template that grants bonus attributes to a character while active. Used to define attribute-based buffs, their effects, and tooltip display in the FishMMO system.

---

## API Access

### Fields
- **public List<BuffAttributeTemplate> BonusAttributes**

	*List of bonus attributes applied by this buff.*

### Methods
- **public override void SecondaryTooltip(Utf16ValueStringBuilder stringBuilder)**

	*Appends a secondary tooltip describing the bonus attributes granted by this buff.*
    *stringBuilder (Utf16ValueStringBuilder): The string builder to append to.*

- **public override void OnApply(Buff buff, ICharacter target)**

	*Applies the bonus attributes to the target when the buff is applied.*
    *buff (Buff): The buff instance being applied.*
    *target (ICharacter): The character receiving the buff.*

- **public override void OnRemove(Buff buff, ICharacter target)**

	*Removes the bonus attributes from the target when the buff is removed.*
    *buff (Buff): The buff instance being removed.*
    *target (ICharacter): The character losing the buff.*

- **public override void OnApplyStack(Buff buff, ICharacter target)**

	*Applies the bonus attributes again when a stack is added (delegates to OnApply).* 
    *buff (Buff): The buff instance being stacked.*
    *target (ICharacter): The character receiving the stack.*

- **public override void OnRemoveStack(Buff buff, ICharacter target)**

	*Removes the bonus attributes again when a stack is removed (delegates to OnRemove).* 
    *buff (Buff): The buff instance being unstacked.*
    *target (ICharacter): The character losing the stack.*

- **public override void OnTick(Buff buff, ICharacter target)**

	*Called on each tick while the buff is active. No operation for attribute buffs.*
    *buff (Buff): The buff instance.*
    *target (ICharacter): The character affected.*

---

## Basic Usage

### Setup
1. Create a new AttributeBuffTemplate ScriptableObject via the Unity editor (Assets > Create > FishMMO > Character > Buff > Attribute Buff).
2. Assign bonus attributes in the Inspector using BuffAttributeTemplate objects.
3. Attach the buff to abilities, items, or events as needed.

### Example
```csharp
// Example 1: Applying an attribute buff to a character
attributeBuffTemplate.OnApply(buffInstance, playerCharacter);

// Example 2: Displaying the secondary tooltip
attributeBuffTemplate.SecondaryTooltip(stringBuilder);
```
---

## Best Practices

- Always validate that BonusAttributes and their templates are assigned before applying effects.
- Use OnApplyStack and OnRemoveStack for stacking logic; they delegate to OnApply/OnRemove for consistency.
- Keep tooltip formatting clear and informative for players.
- Use ScriptableObjects for easy data management and editor integration.
