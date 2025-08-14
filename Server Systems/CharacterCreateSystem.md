# CharacterCreateSystem Tutorial

## Introduction

`CharacterCreateSystem` is a server-side component in FishMMO-Unity responsible for handling character creation requests from clients. It validates input, manages initial character data (attributes, inventory, equipment, abilities, factions), and ensures new characters are created securely and consistently in the database. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing character creation logic in your MMO server.

---

## Features

- Registers and handles character creation requests from clients
- Validates character names, account limits, race, model, and spawn positions
- Creates new character entities and initializes all related data (attributes, inventory, equipment, abilities, factions)
- Broadcasts creation results and new character data to the client
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `CharacterCreateSystem` is typically attached to the login server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers a handler for `CharacterCreateBroadcast` messages from clients.
- On destruction (`Destroying()`), it unregisters the handler to prevent memory leaks.

---

### Character Creation Flow
- When a client sends a `CharacterCreateBroadcast`, the server:
  1. Validates the character name and account.
  2. Checks account character limits and name uniqueness.
  3. Validates race, model, and spawn position.
  4. Creates the character entity and all related data (attributes, inventory, equipment, abilities, factions) in the database.
  5. Broadcasts the result (`CharacterCreateResultBroadcast`) and new character data to the client.
- If any validation fails, the client is notified or disconnected as appropriate.

---

### Key Methods
- `InitializeOnce()`: Registers the character creation broadcast handler.
- `Destroying()`: Unregisters the handler for cleanup.
- `OnServerCharacterCreateBroadcastReceived(NetworkConnection, CharacterCreateBroadcast, Channel)`: Handles the full character creation process, including validation, creation, and response.
- `AddStartingAbilities()`, `AddStartingItems()`, `AddStartingEquipment()`: Helper methods for initializing new character data.

---

## Customization & Extension

- **Validation:** Add custom validation for names, races, or other character properties.
- **Starting Data:** Customize starting abilities, inventory, and equipment via the public lists.
- **Events/Logging:** Add logging or events for character creation attempts and results.

---

## Best Practices

- Always validate all input and account state before creating new characters.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test character creation with various edge cases (duplicate names, invalid data, max characters, etc.).