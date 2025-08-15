## Description
Defines broadcast structures for character selection actions, including requesting, listing, deleting, and selecting characters. Used for networked communication of character selection events between client and server.

---

## API Access

### Fields
- **public struct CharacterRequestListBroadcast : IBroadcast**

	*Broadcast for requesting the list of available characters for the account. No additional data required.*

- **public struct CharacterListBroadcast : IBroadcast**

	*Broadcast for sending the list of available characters to the client. Contains a list of character details.*
    - *List<CharacterDetails> Characters: List of character details for selection.*

- **public struct CharacterDeleteBroadcast : IBroadcast**

	*Broadcast for deleting a character from the account. Contains the name of the character to delete.*
    - *string CharacterName: Name of the character to delete.*

- **public struct CharacterSelectBroadcast : IBroadcast**

	*Broadcast for selecting a character to play. Contains the name of the character to select.*
    - *string CharacterName: Name of the character to select.*

---

## Basic Usage

### Setup
1. Use these broadcast structs to send and receive character selection actions between client and server.
2. Populate the fields as required for each character selection operation (request, list, delete, select).

### Example
```csharp
// Example 1: Requesting character list
CharacterRequestListBroadcast request = new CharacterRequestListBroadcast();
networkManager.ClientManager.Broadcast(request);

// Example 2: Sending character list
CharacterListBroadcast list = new CharacterListBroadcast {
    Characters = new List<CharacterDetails>()
};
networkManager.ClientManager.Broadcast(list);

// Example 3: Deleting a character
CharacterDeleteBroadcast delete = new CharacterDeleteBroadcast {
    CharacterName = "Lira"
};
networkManager.ClientManager.Broadcast(delete);

// Example 4: Selecting a character
CharacterSelectBroadcast select = new CharacterSelectBroadcast {
    CharacterName = "Lira"
};
networkManager.ClientManager.Broadcast(select);
```
---

## Best Practices

- Always validate character names before sending delete or select broadcasts.
- Use the provided broadcast structs for clear, type-safe network communication.
- Keep character selection logic modular and well-documented for maintainability.
