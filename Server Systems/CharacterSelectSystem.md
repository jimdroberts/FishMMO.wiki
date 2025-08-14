# CharacterSelectSystem Tutorial

## Introduction

`CharacterSelectSystem` is a server-side component in FishMMO-Unity responsible for handling character selection, listing, and deletion requests from clients. It manages the retrieval and update of character data, enforces account ownership, and coordinates the transition from character selection to world server connection. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing character selection logic in your MMO server.

---

## Features

- Registers and handles character list, delete, and select requests from clients
- Retrieves character lists for authenticated accounts
- Deletes characters (with optional data retention for recovery/auditing)
- Validates character ownership and existence before selection
- Broadcasts updated character lists and world server lists to clients
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `CharacterSelectSystem` is typically attached to the login server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers handlers for `CharacterRequestListBroadcast`, `CharacterDeleteBroadcast`, and `CharacterSelectBroadcast` messages from clients.
- On destruction (`Destroying()`), it unregisters the handlers to prevent memory leaks.

---

### Character Selection Flow
- **List Characters:** When a client requests their character list, the server loads all character details for the account and broadcasts them back.
- **Delete Character:** When a client requests deletion, the server removes the character (optionally retaining data) and notifies the client.
- **Select Character:** When a client selects a character, the server validates ownership, sets the selected character, and sends the world server list to the client.
- If any validation fails, the client is disconnected for security.

---

### Key Methods
- `InitializeOnce()`: Registers the character list, delete, and select broadcast handlers.
- `Destroying()`: Unregisters the handlers for cleanup.
- `OnServerCharacterRequestListBroadcastReceived(NetworkConnection, CharacterRequestListBroadcast, Channel)`: Handles character list requests.
- `OnServerCharacterDeleteBroadcastReceived(NetworkConnection, CharacterDeleteBroadcast, Channel)`: Handles character deletion requests.
- `OnServerCharacterSelectBroadcastReceived(NetworkConnection, CharacterSelectBroadcast, Channel)`: Handles character selection and world server list broadcast.

---

## Customization & Extension

- **Data Retention:** Use the `KeepDeleteData` flag to retain deleted character data for auditing or recovery.
- **Validation:** Add custom validation or logging for character actions.
- **Events/Logging:** Add events or logs for character list, delete, and select actions.

---

## Best Practices

- Always validate account ownership and character existence before processing requests.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test character selection, listing, and deletion with various edge cases (no characters, invalid names, etc.).