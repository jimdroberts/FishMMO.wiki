## Description
ScriptableObject event triggered before the primary ability object is spawned. Inherits from `AbilityEvent` and is used to define custom logic or effects that occur prior to spawning an ability object in the FishMMO system.

---

## API Access

### Methods
- **(Inherited) Methods from AbilityEvent**

	*All methods from the base `AbilityEvent` class are available. This class does not add new methods or fields.*

---

## Basic Usage

### Setup
1. Create a new `AbilityOnPreSpawnEvent` asset via the Unity menu: FishMMO/Abilities/Events/Ability On Pre Spawn Event.
2. Assign the event asset to an ability or object that should trigger logic before spawning.
3. Configure any inherited fields or properties as needed in the Inspector.
4. Integrate with the ability system to ensure the event is triggered at the correct time.

### Example
```csharp
// Example 1: Using AbilityOnPreSpawnEvent

// This example demonstrates how to create and assign an AbilityOnPreSpawnEvent
// to an ability object so that custom logic is triggered before the object is spawned.

// 1. In Unity, create a new AbilityOnPreSpawnEvent asset.
// 2. Assign it to the relevant ability or prefab.
// 3. Implement any custom logic in scripts that listen for the event.
```
