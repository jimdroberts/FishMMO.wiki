## Description
ScriptableObject for overriding the ability type in an event. Used to specify a different `AbilityType` for an ability or event in the FishMMO system, allowing for dynamic changes to ability categorization.

---

## API Access

### Fields
- **public AbilityType OverrideAbilityType**

	*The ability type to override with this event.*

---

## Basic Usage

### Setup
1. Create a new `AbilityTypeOverrideEventType` asset via the Unity menu: FishMMO/Character/Ability/Override Event/Ability Type Override.
2. Assign the asset to an ability or event that requires a type override.
3. Set the `OverrideAbilityType` field to the desired value in the Inspector.
4. Integrate with ability logic to ensure the override is respected during event processing.

### Example
```csharp
// Example 1: Using AbilityTypeOverrideEventType

// This example demonstrates how to create and assign an AbilityTypeOverrideEventType
// to override the ability type for a specific event or ability.

// 1. In Unity, create a new AbilityTypeOverrideEventType asset.
// 2. Assign it to the relevant ability or event.
// 3. Set the OverrideAbilityType field as needed.
```
