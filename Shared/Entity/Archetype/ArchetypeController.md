## Description
Controls the archetype state for a character, providing access to the current archetype template. Used to manage and expose the character's archetype in the FishMMO system.

---

## API Access

### Properties
- **public ArchetypeTemplate Template { get; }**

	*The archetype template currently assigned to this character.*

---

## Basic Usage

### Setup
1. Attach the ArchetypeController to the character GameObject.
2. Assign or update the Template property as needed to reflect the character's archetype.

### Example
```csharp
// Example 1: Accessing the current archetype template
var template = archetypeController.Template;

// Example 2: Checking if the character has a specific archetype
if (archetypeController.Template == someArchetypeTemplate) {
    // Perform logic for this archetype
}
```
---

## Best Practices

- Ensure the Template property is kept in sync with the character's progression and unlocks.
- Use the Template property to drive UI and gameplay logic related to archetypes.
- Extend the controller with additional logic as needed for your game's requirements.
