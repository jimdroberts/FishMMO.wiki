## Description
Represents a player's progress toward a specific achievement, including current tier, value, and template reference. Used to track and manage achievement progress and rewards for players in FishMMO.

---

## API Access

### Fields
- **public byte CurrentTier**

	*The current tier of the achievement (0-based index).* 

- **public uint CurrentValue**

	*The current value/progress for the achievement (e.g., kills, points).* 

### Properties
- **public AchievementTemplate Template { get; private set; }**

	*The template that defines this achievement's structure, tiers, and rewards.*

- **public uint NextTierValue**

	*The value required to reach the next tier, or 0 if at max tier. Returns 0 if there are no tiers or if the current tier is the last one.*

### Methods
- **public Achievement(int templateID)**

	*Creates a new achievement with the given template ID, starting at tier 0 and value 0.*
	*Parameters: int templateID — The template ID for the achievement.*

- **public Achievement(int templateID, byte tier, uint value)**

	*Creates a new achievement with the given template ID, tier, and value.*
	*Parameters: int templateID — The template ID for the achievement; byte tier — The current tier (0-based index); uint value — The current value/progress.*

---

## Basic Usage

### Setup
1. Create an `Achievement` instance by providing a valid template ID.
2. Use the `CurrentTier` and `CurrentValue` fields to track player progress.
3. Access the `Template` property for achievement structure and rewards.
4. Use the `NextTierValue` property to determine progress toward the next tier.

### Example
```csharp
// Example 1: Creating a new achievement for a player
Achievement achievement = new Achievement(templateID);

// Example 2: Checking progress and advancing tiers
if (achievement.CurrentValue >= achievement.NextTierValue)
{
    achievement.CurrentTier++;
    achievement.CurrentValue = 0;
    // Grant rewards, notify player, etc.
}
```
---

## Best Practices

- Always validate the template ID before creating an `Achievement` instance to avoid null references.
- Use the `NextTierValue` property to guide UI progress bars and notifications.
- Store and update `CurrentTier` and `CurrentValue` persistently for each player.
- Reference the `Template` for reward and tier information rather than duplicating data.
