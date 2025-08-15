## Description
Interface for faction controllers, providing access and management for all faction relationships and reputation values. Used to read, modify, and synchronize faction standings for a character.

---

## API Access

### Fields
- **static Action<ICharacter, Faction> OnUpdateFaction**

	*Event invoked when a faction is updated (standing changes). Parameters: character, updated faction.*

### Properties
- **bool IsAggressive { get; set; }**

	*Gets or sets whether the character is aggressive (treats others as enemies).* 

- **Dictionary<int, Faction> Factions { get; }**

	*Dictionary of all factions and their standing values, keyed by template ID.*

- **Dictionary<int, Faction> Allied { get; }**

	*Dictionary of allied factions (positive standing), keyed by template ID.*

- **Dictionary<int, Faction> Neutral { get; }**

	*Dictionary of neutral factions (zero standing), keyed by template ID.*

- **Dictionary<int, Faction> Hostile { get; }**

	*Dictionary of hostile factions (negative standing), keyed by template ID.*

- **RaceTemplate RaceTemplate { get; }**

	*The race template associated with this character, used for initial faction setup.*

### Methods
- **void CopyFrom(IFactionController factionController)**

	*Copies all faction data from another faction controller.*
	*factionController (IFactionController): The source faction controller to copy from.*

- **void SetFaction(int templateID, int value, bool skipEvent = false)**

	*Sets the value for a specific faction by template ID. Optionally skips event notification.*
	*templateID (int): Template ID of the faction.*
	*value (int): New value to set.*
	*skipEvent (bool): If true, skips event notification.*

- **void AdjustFaction(IFactionController defenderFactionController, float alliedPercentToSubtract, float hostilePercentToAdd)**

	*Adjusts faction standings based on another controller's allied/hostile groups and specified percentages.*
	*defenderFactionController (IFactionController): The other faction controller to compare against.*
	*alliedPercentToSubtract (float): Percentage of allied standing to subtract.*
	*hostilePercentToAdd (float): Percentage of hostile standing to add.*

- **void Add(FactionTemplate template, int amount = 1)**

	*Adds an amount to the value of a specific faction.*
	*template (FactionTemplate): Faction template to adjust.*
	*amount (int): Amount to add (default 1).* 

- **FactionAllianceLevel GetAllianceLevel(IFactionController otherFactionController)**

	*Gets the alliance level (Ally, Neutral, Enemy) between this character and another faction controller.*
	*otherFactionController (IFactionController): The other faction controller to compare against.*
	*Returns: Alliance level (Ally, Neutral, Enemy).* 

- **Color GetAllianceLevelColor(IFactionController otherFactionController)**

	*Gets the color representing the alliance level between this character and another faction controller.*
	*otherFactionController (IFactionController): The other faction controller to compare against.*
	*Returns: Color representing the alliance level.*

---

## Basic Usage

### Setup
1. Implement IFactionController on your character or controller class.
2. Provide logic for managing faction relationships, updating standings, and handling events.
3. Use the provided methods and properties to read, modify, and synchronize faction data.

### Example
```csharp
// Example 1: Implementing IFactionController
public class MyFactionController : IFactionController {
    // Implement all required properties and methods...
}

// Example 2: Using the interface
factionController.SetFaction(templateID, 1000);
FactionAllianceLevel level = factionController.GetAllianceLevel(otherController);
```
---

## Best Practices

- Always fire OnUpdateFaction when a faction's standing changes to keep systems in sync.
- Use the provided dictionaries to efficiently look up and update faction standings.
- Implement all interface methods and properties to ensure full compatibility with the faction system.
