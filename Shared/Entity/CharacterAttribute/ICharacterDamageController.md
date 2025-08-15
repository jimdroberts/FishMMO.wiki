## Description
Interface for character damage controllers, providing damage, healing, and death logic for a character. Includes static events for global damage/heal/kill notifications and resource management properties in the FishMMO system.

---

## API Access

### Fields
- **static Action<ICharacter, ICharacter, int, DamageAttributeTemplate> OnDamaged**

	*Event invoked when a character is damaged. Parameters: attacker, defender, amount, damage type.*

- **static Action<ICharacter, ICharacter> OnKilled**

	*Event invoked when a character is killed. Parameters: killer, victim.*

- **static Action<ICharacter, ICharacter, int> OnHealed**

	*Event invoked when a character is healed. Parameters: healer, healed, amount.*

### Properties
- **bool Immortal { get; set; }**

	*Gets or sets whether the character is immortal (cannot be damaged or killed).*

- **bool IsAlive { get; }**

	*Returns true if the character is alive (resource attribute's current value is above zero).*

- **CharacterResourceAttribute ResourceInstance { get; }**

	*Gets the cached health resource attribute for this character.*

### Methods
- **void Kill(ICharacter killer)**

	*Kills the character, optionally specifying the killer.*
    *killer (ICharacter): The character responsible for the kill (can be null).*

- **void CompleteHeal()**

	*Fully heals the character to maximum resource value.*

---

## Basic Usage

### Setup
1. Implement the ICharacterDamageController interface in your character controller class.
2. Use the Immortal property to control whether the character can be damaged or killed.
3. Use Kill and CompleteHeal methods to manage health and death logic.

### Example
```csharp
// Example 1: Killing a character
characterDamageController.Kill(attacker);

// Example 2: Fully healing a character
characterDamageController.CompleteHeal();
```
---

## Best Practices

- Use the OnDamaged, OnKilled, and OnHealed events to trigger global notifications or UI updates.
- Always check IsAlive before applying damage or healing.
- Use the Immortal property for invulnerability logic (e.g., during cutscenes or respawn).
- Implement all interface methods and properties for robust combat logic.
