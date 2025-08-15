## Description
ObjectSpawnType is an enumeration for FishMMO that defines the method used to select which object to spawn from the spawner's list. It provides options for linear, random, and weighted random selection, allowing for flexible and varied spawning strategies in the game world.

---

## API Access

### Fields
- **Linear = 0**

	*Spawn objects in linear order, cycling through the list.*

- **Random**

	*Spawn objects at random from the list.*

- **Weighted**

	*Spawn objects based on weighted random selection using spawn chances.*

---

## Basic Usage

### Setup
1. Assign the desired ObjectSpawnType to the SpawnType field of an ObjectSpawner.
2. Configure the spawner's spawnable list and spawn logic as needed.

### Example
```csharp
// Example 1: Setting the spawn type in code
objectSpawner.SpawnType = ObjectSpawnType.Weighted;

// Example 2: Using the enum in a switch statement
switch (objectSpawner.SpawnType)
{
    case ObjectSpawnType.Linear:
        // Linear spawn logic
        break;
    case ObjectSpawnType.Random:
        // Random spawn logic
        break;
    case ObjectSpawnType.Weighted:
        // Weighted spawn logic
        break;
}
```
---

## Best Practices

- Use Linear for predictable, round-robin spawning.
- Use Random for varied, unpredictable spawns.
- Use Weighted to control spawn frequency based on custom spawn chances.
- Document the intended spawn strategy for each spawner for clarity.
