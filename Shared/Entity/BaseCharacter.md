## Description
Abstract base class for all networked character entities in the game. Provides core properties, behaviour registration, flag management, and prefab/model instantiation.

---

## API Access

### Fields
- **protected Dictionary<Type, ICharacterBehaviour> Behaviours**

	*Dictionary mapping behaviour interface types to their implementations for this character.*

- **public long ID { get; set; }**

	*Unique network identifier for this character.*

- **public string Name { get; }**

	*The name of the character, mapped to the GameObject's name.*

- **public Transform Transform { get; private set; }**

	*Cached reference to the character's Transform component.*

- **public GameObject GameObject { get; private set; }**

	*Cached reference to the character's GameObject.*

- **public Collider Collider { get; set; }**

	*Collider attached to the character, used for physics and interactions.*

- **public virtual bool IsTeleporting**

	*Indicates if the character is currently teleporting. Override in derived classes for custom logic.*

- **public int Flags { get; set; }**

	*Bitwise flags representing character state and attributes.*

#if !UNITY_SERVER
- **public Transform MeshRoot { get; }**

	*The root transform for the character's mesh/model hierarchy.*

- **public TextMeshPro CharacterNameLabel { get; set; }**

	*The TextMeshPro label displaying the character's name above their model.*

- **public TextMeshPro CharacterGuildLabel { get; set; }**

	*The TextMeshPro label displaying the character's guild above their model.*
#endif

### Methods
- **public void EnableFlags(CharacterFlags flags)**

	*Enables the specified character flags using bitwise operations.*
    *Parameters:*
    - *CharacterFlags flags: Flags to enable.*

- **public void DisableFlags(CharacterFlags flags)**

	*Disables the specified character flags using bitwise operations.*
    *Parameters:*
    - *CharacterFlags flags: Flags to disable.*

#if !UNITY_SERVER
- **public void InstantiateRaceModelFromIndex(RaceTemplate raceTemplate, int modelIndex)**

	*Instantiates the character's race model prefab at the specified index and attaches it to the mesh root. Removes any previous child models except for labels and special points.*
    *Parameters:*
    - *RaceTemplate raceTemplate: The race template containing model references.*
    - *int modelIndex: The index of the model to instantiate.*
#endif

- **void Awake()**

	*Unity Awake callback. Initializes core references, sets layer, and initializes all attached character behaviours.*

- **public virtual void OnAwake()**

	*Called after all CharacterBehaviours have called InitializeOnce. Override for custom initialization logic.*

- **public void RegisterCharacterBehaviour(ICharacterBehaviour behaviour)**

	*Registers a character behaviour implementation for all supported interfaces. Only interfaces derived from ICharacterBehaviour are registered.*
    *Parameters:*
    - *ICharacterBehaviour behaviour: The behaviour instance to register.*

- **public void UnregisterCharacterBehaviour(ICharacterBehaviour behaviour)**

	*Unregisters a character behaviour implementation for all supported interfaces. Removes the behaviour from the dictionary for each interface it implements.*
    *Parameters:*
    - *ICharacterBehaviour behaviour: The behaviour instance to unregister.*

- **public bool TryGet<T>(out T control) where T : class, ICharacterBehaviour**

	*Attempts to retrieve a registered character behaviour for the specified interface type.*
    *Parameters:*
    - *out T control: The behaviour instance if found, otherwise null.*
    *Returns: bool (True if the behaviour is found; otherwise, false.)*
    *Throws: UnityException if T is not an interface.*

- **public T Get<T>() where T : class, ICharacterBehaviour**

	*Retrieves a registered character behaviour for the specified interface type, or null if not found.*
    *Returns: T (The behaviour instance if found; otherwise, null.)*
    *Throws: UnityException if T is not an interface.*

---

## Basic Usage

### Setup
1. Inherit from `BaseCharacter` to create custom character types.
2. Register and implement character behaviours by implementing `ICharacterBehaviour` interfaces.
3. Assign required references (collider, mesh root, labels) in the Inspector or via code.

### Example
```csharp
// Example 1: Creating a custom character
public class PlayerCharacter : BaseCharacter {
    // Implement custom logic and behaviours
}

// Example 2: Registering a behaviour
ICharacterBehaviour behaviour = new SomeCharacterBehaviour();
myCharacter.RegisterCharacterBehaviour(behaviour);

// Example 3: Accessing a registered behaviour
if (myCharacter.TryGet<IMovementBehaviour>(out var movement)) {
    movement.MoveTo(targetPosition);
}
```
---

## Best Practices

- Always unregister behaviours when they are no longer needed to avoid memory leaks.
- Use bitwise flags for efficient state management.
- Use the provided prefab/model instantiation logic to manage character visuals.
- Keep the character's GameObject and Transform references up to date for performance.
- Use interfaces for behaviours to maximize flexibility and testability.
