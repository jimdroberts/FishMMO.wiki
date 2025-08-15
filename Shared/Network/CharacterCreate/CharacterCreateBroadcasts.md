## Description
Defines broadcast structures for character creation actions, including sending character creation requests and reporting the result. Used for networked communication of character creation events between client and server.

---

## API Access

### Fields
- **public struct CharacterCreateBroadcast : IBroadcast**

	*Broadcast for creating a new character. Contains character name, race, model, and spawn location details.*
    - *string CharacterName: Name of the character to create.*
    - *int RaceTemplateID: Template ID for the character's race.*
    - *int ModelIndex: Index of the character model to use.*
    - *string SceneName: Name of the scene where the character will be spawned.*
    - *string SpawnerName: Name of the spawner to use for character placement.*

- **public struct CharacterCreateResultBroadcast : IBroadcast**

	*Broadcast for reporting the result of a character creation attempt. Contains the result status.*
    - *CharacterCreateResult Result: Result of the character creation operation.*

---

## Basic Usage

### Setup
1. Use these broadcast structs to send and receive character creation requests and results between client and server.
2. Populate the fields as required for each character creation operation.

### Example
```csharp
// Example 1: Creating a character
CharacterCreateBroadcast create = new CharacterCreateBroadcast {
    CharacterName = "Aria",
    RaceTemplateID = 2,
    ModelIndex = 1,
    SceneName = "StartTown",
    SpawnerName = "MainGate"
};
networkManager.ClientManager.Broadcast(create);

// Example 2: Reporting character creation result
CharacterCreateResultBroadcast result = new CharacterCreateResultBroadcast {
    Result = CharacterCreateResult.Success
};
networkManager.ClientManager.Broadcast(result);
```
---

## Best Practices

- Always validate character names and template IDs before sending creation requests.
- Handle all possible result statuses when processing character creation results.
- Use the provided broadcast structs for clear, type-safe network communication.
- Keep character creation logic modular and well-documented for maintainability.
