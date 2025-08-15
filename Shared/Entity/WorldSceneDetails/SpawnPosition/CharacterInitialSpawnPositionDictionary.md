## Description
CharacterInitialSpawnPositionDictionary is a serializable dictionary for FishMMO that maps string keys to CharacterInitialSpawnPositionDetails. It is used to store and retrieve initial spawn locations and settings for characters, enabling flexible and organized management of multiple initial spawn points.

---

## Basic Usage

### Setup
1. Create a new CharacterInitialSpawnPositionDictionary instance.
2. Add entries mapping string keys (e.g., character names or IDs) to CharacterInitialSpawnPositionDetails instances.
3. Use the dictionary to store and retrieve initial spawn data as needed.

### Example
```csharp
// Example 1: Adding initial spawn positions to the dictionary
CharacterInitialSpawnPositionDictionary spawnDict = new CharacterInitialSpawnPositionDictionary();
spawnDict["Player1"] = new CharacterInitialSpawnPositionDetails { Position = new Vector3(0, 1, 0), Rotation = Quaternion.identity };
spawnDict["Player2"] = new CharacterInitialSpawnPositionDetails { Position = new Vector3(10, 1, 0), Rotation = Quaternion.Euler(0, 90, 0) };

// Example 2: Retrieving an initial spawn position
CharacterInitialSpawnPositionDetails details = spawnDict["Player1"];
```
---

## Best Practices

- Use descriptive string keys (such as character names or unique IDs) for clarity and maintainability.
- Store all relevant initial spawn data in CharacterInitialSpawnPositionDetails for each entry.
- Document the intended use and structure of the dictionary for future reference.
