## Description
Interface for character behaviour components that can be registered to a character. Defines lifecycle methods for initialization and client state changes.

---

## API Access

### Fields
- **ICharacter Character { get; }**

	*The character this behaviour is attached to.*

- **bool Initialized { get; }**

	*True if this behaviour has been initialized for its character.*

### Methods
- **void InitializeOnce(ICharacter character)**

	*Initializes the behaviour with the specified character. Called once per behaviour instance.*
    *Parameters:*
    - *ICharacter character: The character to initialize for.*

- **void OnStartCharacter()**

	*Called when the character starts on the client. Use for local client initialization.*

- **void OnStopCharacter()**

	*Called when the character stops on the client. Use for local client cleanup.*

---

## Basic Usage

### Setup
1. Implement `ICharacterBehaviour` for all character behaviour components you want to register to a character.
2. Register the behaviour with a character using the appropriate method.
3. Use the lifecycle methods to manage initialization and cleanup logic.

### Example
```csharp
// Example 1: Implementing ICharacterBehaviour
public class CustomBehaviour : MonoBehaviour, ICharacterBehaviour {
    public ICharacter Character { get; private set; }
    public bool Initialized { get; private set; }
    public void InitializeOnce(ICharacter character) {
        Character = character;
        Initialized = true;
        // Custom initialization logic
    }
    public void OnStartCharacter() {
        // Client-side setup
    }
    public void OnStopCharacter() {
        // Client-side cleanup
    }
}

// Example 2: Registering a behaviour
ICharacter character = ...;
ICharacterBehaviour behaviour = new CustomBehaviour();
character.RegisterCharacterBehaviour(behaviour);
```
---

## Best Practices

- Always implement all required methods when creating a new character behaviour.
- Use the `Initialized` flag to prevent duplicate initialization.
- Register and unregister behaviours to enable modular and extensible character logic.
- Use the provided interface for type safety and consistency across character systems.
