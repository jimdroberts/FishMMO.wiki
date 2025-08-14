# CharacterBehaviour Tutorial

## Introduction

`CharacterBehaviour` is an abstract base class in FishMMO-Unity for creating modular, network-aware components that attach to character entities. It provides a structured way to manage initialization, registration, and lifecycle events for character logic, and is designed to work seamlessly with both client and server code using FishNet networking.

---

## 1. What is CharacterBehaviour?

- Inherits from `NetworkBehaviour` (FishNet) and implements `ICharacterBehaviour`.
- Used as a base for all scripts that add functionality to networked characters (e.g., movement, combat, abilities).
- Handles registration with the character entity and provides hooks for initialization and cleanup.

---

## 2. How Does CharacterBehaviour Interface Between Client and Server?

- **NetworkBehaviour Base**: By inheriting from `NetworkBehaviour`, `CharacterBehaviour` can use FishNet's built-in networking features, such as RPCs, networked variables, and authority checks.
- **Lifecycle Hooks**: Methods like `OnStartCharacter` and `OnStopCharacter` are called at appropriate times on the client, allowing you to initialize or clean up client-specific logic (e.g., input, UI, effects).
- **Initialization**: The `InitializeOnce(ICharacter character)` method ensures that each behaviour is only initialized once per character, regardless of whether it's running on the client or server.
- **Registration**: Behaviours register themselves with the character, making it easy for the character to manage and broadcast events to all attached behaviours.
- **Separation of Concerns**: By overriding virtual methods, you can implement logic that runs only on the server, only on the client, or on both, depending on your needs.

---

## 3. Basic Usage

### Creating a Custom CharacterBehaviour

```csharp
public class MyMovementBehaviour : CharacterBehaviour
{
    public override void InitializeOnce()
    {
        // Custom initialization logic
    }

    public override void OnStartCharacter()
    {
        // Client-side setup (e.g., enable input)
    }

    public override void OnStopCharacter()
    {
        // Client-side cleanup (e.g., disable input)
    }
}
```

### Attaching to a Character

- Add your custom `CharacterBehaviour` script to a character prefab.
- The system will automatically call `InitializeOnce` and register the behaviour when the character is spawned.

---

## 4. Lifecycle Overview

- **Awake / OnAwake**: Early setup before the character reference is set.
- **InitializeOnce**: Called once per behaviour instance, after the character is assigned.
- **OnStartCharacter**: Called after the client starts for this character (e.g., after spawning or gaining authority).
- **OnStopCharacter**: Called before the client stops for this character (e.g., before despawning or losing authority).
- **OnDestroy / OnDestroying**: Cleanup and unregistration when the behaviour or character is destroyed.

---

## 5. Best Practices

- Use `OnStartCharacter` and `OnStopCharacter` for client-specific logic (UI, input, effects).
- Use `InitializeOnce` for logic that should run on both client and server.
- Always unregister your behaviour in `OnDestroying` to avoid memory leaks.
- Leverage FishNet's networking features (e.g., RPCs) within your `CharacterBehaviour` for client-server communication.