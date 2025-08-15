## Description
ScriptableObject database for storing and retrieving achievement templates by name. Provides a centralized, serializable dictionary for managing all achievement templates in FishMMO.

---

## API Access

### Fields
- **private AchievementDictionary achievements**

	*The backing field for the achievements dictionary.*

### Properties
- **public AchievementDictionary Achievements**

	*Public accessor for the achievements dictionary.*

### Methods
- **public AchievementTemplate GetAchievement(string name)**

	*Retrieves an achievement template by name, or null if not found.*
	*Parameters: string name — The name of the achievement to retrieve.*
	*Returns: AchievementTemplate — The achievement template if found, otherwise null.*

---

## Basic Usage

### Setup
1. Create a new `AchievementTemplateDatabase` asset via the Unity Editor (right-click in Project window > Create > FishMMO > Character > Achievement > Database).
2. Add achievement templates to the database by assigning them in the Inspector.
3. Reference the database in your achievement or progression systems as needed.
4. Use the `GetAchievement` method to retrieve templates by name at runtime.

### Example
```csharp
// Example 1: Retrieving an achievement template by name
AchievementTemplateDatabase db = ...; // Reference to the asset
AchievementTemplate achievement = db.GetAchievement("FirstCatch");

// Example 2: Iterating through all achievements
foreach (var kvp in db.Achievements)
{
    string name = kvp.Key;
    AchievementTemplate template = kvp.Value;
    // Process each achievement template
}
```
---

## Best Practices

- Use unique, descriptive names for achievements to avoid conflicts in the dictionary.
- Keep the database asset updated as new achievements are added to the game.
- Use the database as the single source of truth for achievement templates to ensure consistency.
- Validate achievement names in code before attempting to retrieve them to avoid null results.
