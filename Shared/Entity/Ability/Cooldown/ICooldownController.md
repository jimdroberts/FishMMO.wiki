## Description
Interface for a cooldown controller, which manages ability cooldowns for a character. Provides methods for reading/writing cooldown data, updating cooldowns, and managing cooldown states for abilities. Used as part of the FishMMO ability system to ensure abilities respect cooldown timers and synchronize cooldown state across the network.

---

## API Access

### Fields
- **static Action<long, CooldownInstance> OnAddCooldown**

	*Event invoked when a cooldown is added.*

- **static Action<long, CooldownInstance> OnUpdateCooldown**

	*Event invoked when a cooldown is updated.*

- **static Action<long> OnRemoveCooldown**

	*Event invoked when a cooldown is removed.*

### Methods
- **void Read(Reader reader)**

	*Reads cooldown data from a network reader.*
    *Parameters:*
    - *Reader reader: The network reader to read cooldown data from.*

- **void Write(Writer writer)**

	*Writes cooldown data to a network writer.*
    *Parameters:*
    - *Writer writer: The network writer to write cooldown data to.*

- **void OnTick(float deltaTime)**

	*Updates cooldowns by the given delta time.*
    *Parameters:*
    - *float deltaTime: Time to subtract from each cooldown.*

- **bool IsOnCooldown(long id)**

	*Checks if an ability is on cooldown.*
    *Parameters:*
    - *long id: Ability ID.*
    *Returns:*
    - *bool: True if on cooldown, otherwise false.*

- **bool TryGetCooldown(long id, out float cooldown)**

	*Tries to get the remaining cooldown time for an ability.*
    *Parameters:*
    - *long id: Ability ID.*
    - *out float cooldown: Remaining cooldown time.*
    *Returns:*
    - *bool: True if found, otherwise false.*

- **void AddCooldown(long id, CooldownInstance cooldown)**

	*Adds a cooldown for the specified ability.*
    *Parameters:*
    - *long id: Ability ID.*
    - *CooldownInstance cooldown: Cooldown instance to add.*

- **void RemoveCooldown(long id)**

	*Removes the cooldown for the specified ability.*
    *Parameters:*
    - *long id: Ability ID.*

- **void Clear()**

	*Clears all cooldowns.*

---

## Basic Usage

### Setup
1. Requires implementation by a class that also implements `ICharacterBehaviour`.
2. Integrate with the ability system to manage cooldowns for abilities.
3. Ensure network serialization is handled via `Read` and `Write` methods.
4. Initialize the controller as part of the character or ability system startup.

### Example
```csharp
// Example 1: Implementing a Cooldown Controller

// This example demonstrates a basic implementation of the ICooldownController interface
// for managing ability cooldowns on a character. The implementation should handle
// adding, updating, and removing cooldowns, as well as network serialization.

public class MyCooldownController : ICooldownController
{
    // Implement all interface methods and events here.
}
```
