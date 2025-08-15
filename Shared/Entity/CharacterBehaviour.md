## Description
Abstract base class for character-related behaviours attached to networked characters. Handles initialization, registration, and lifecycle events for character behaviours.

---

## API Access

### Fields
- **public ICharacter Character { get; protected set; }**

	*Reference to the character this behaviour is attached to.*

- **public IPlayerCharacter PlayerCharacter { get; protected set; }**

	*Reference to the player character, if applicable.*

- **public bool Initialized { get; private set; }**

	*True if this behaviour has been initialized for its character.*

### Methods
- **public void InitializeOnce(ICharacter character)**

	*Initializes this behaviour for the specified character, registers it, and calls custom initialization. Only runs once per behaviour instance.*
    *Parameters:*
    - *ICharacter character: The character to initialize for.*

- **public virtual void InitializeOnce()**

	*Called after registration for custom initialization logic. Override in derived classes.*

- **protected void Awake()**

	*Unity Awake callback. Called before InitializeOnce; character reference will not be set yet. Use for early setup logic.*

- **public virtual void OnAwake()**

	*Called before InitializeOnce, character will not be set yet. Override for early setup.*

- **private void OnDestroy()**

	*Unity OnDestroy callback. Unregisters this behaviour from its character and calls custom cleanup.*

- **public virtual void OnDestroying()**

	*Called during OnDestroy for custom cleanup logic. Override in derived classes.*

- **public virtual void OnStartCharacter()**

	*Called after Character.OnStartClient. Use this for local client initialization.*

- **public virtual void OnStopCharacter()**

	*Called right before Character.OnStopClient. Use this for local client cleanup.*

---

## Basic Usage

### Setup
1. Inherit from `CharacterBehaviour` to create custom character behaviour scripts.
2. Implement or override lifecycle methods as needed for your behaviour.
3. Attach the behaviour to a character GameObject in the scene or via code.

### Example
```csharp
// Example 1: Creating a custom character behaviour
public class CustomMovementBehaviour : CharacterBehaviour {
    public override void InitializeOnce() {
        // Custom initialization logic
    }
    public override void OnStartCharacter() {
        // Client-side setup
    }
    public override void OnStopCharacter() {
        // Client-side cleanup
    }
}

// Example 2: Registering a behaviour
ICharacter character = ...;
CustomMovementBehaviour behaviour = character.GameObject.AddComponent<CustomMovementBehaviour>();
behaviour.InitializeOnce(character);
```
---

## Best Practices

- Always call `InitializeOnce` when attaching behaviours to ensure proper registration.
- Override lifecycle methods for setup and cleanup logic specific to your behaviour.
- Unregister behaviours in `OnDestroy` to avoid memory leaks or dangling references.
- Use the `Initialized` flag to prevent duplicate initialization.
- Use protected and virtual methods to allow extensibility in derived classes.
