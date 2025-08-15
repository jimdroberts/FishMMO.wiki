## Description
Interface for controllers that manage pet entities, including summoning and destruction events. Used to define the contract for pet management in FishMMO.

---

## API Access

### Fields
- **static Action<Pet> OnPetSummoned**

	*Event triggered when a pet is summoned. Provides the summoned pet instance.*

- **static Action OnPetDestroyed**

	*Event triggered when a pet is destroyed.*

### Properties
- **Pet Pet { get; set; }**

	*The pet instance managed by this controller.*

---

## Basic Usage

### Setup
1. Implement the `IPetController` interface in your pet controller class.
2. Handle the `OnPetSummoned` and `OnPetDestroyed` events as needed.
3. Assign and manage the `Pet` property in your implementation.

### Example
```csharp
// Example 1: Implementing IPetController in a custom pet controller
public class CustomPetController : MonoBehaviour, IPetController
{
    public Pet Pet { get; set; }
    // Implement event handling and pet management logic here
}
```

---

## Best Practices

- Use the `OnPetSummoned` and `OnPetDestroyed` events to trigger game logic when pets are summoned or destroyed.
- Always assign the `Pet` property to the current pet instance for consistent management.
- Implement the interface to decouple pet logic from specific controller implementations.
