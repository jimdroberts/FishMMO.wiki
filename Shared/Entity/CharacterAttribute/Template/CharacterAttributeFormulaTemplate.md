## Description
Abstract base class for defining formulas that calculate bonuses for character attributes. Inherit from this ScriptableObject to implement custom logic for how one attribute affects another in the FishMMO system.

---

## API Access

### Methods
- **public abstract int CalculateBonus(CharacterAttribute self, CharacterAttribute bonusAttribute)**

	*Calculates the bonus value that bonusAttribute contributes to self. Override this method to implement custom attribute interaction logic (e.g., how Strength increases Health).*
    *self (CharacterAttribute): The attribute receiving the bonus (the owner).* 
    *bonusAttribute (CharacterAttribute): The attribute providing the bonus (the child or dependency).* 
    *Returns the calculated bonus value to apply to self (int).*

---

## Basic Usage

### Setup
1. Create a new class inheriting from CharacterAttributeFormulaTemplate for each formula type.
2. Implement the CalculateBonus method to define the bonus logic.
3. Assign the formula ScriptableObject to character attribute templates as needed.

### Example
```csharp
// Example 1: Implementing a custom formula
public class MyFormula : CharacterAttributeFormulaTemplate {
    public override int CalculateBonus(CharacterAttribute self, CharacterAttribute bonusAttribute) {
        return bonusAttribute.FinalValue * 2;
    }
}

// Example 2: Assigning the formula to an attribute template
attributeTemplate.Formula = myFormula;
```
---

## Best Practices

- Always implement the CalculateBonus method in derived formula classes.
- Use ScriptableObjects for easy editor integration and reuse.
- Keep formula logic simple and well-documented for maintainability.
