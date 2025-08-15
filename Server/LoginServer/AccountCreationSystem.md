## Description
`AccountCreationSystem` handles account creation requests on the login server in FishMMO. It decrypts credentials, validates them, and attempts to create new accounts in the database, broadcasting the result to the client.

---

## API Access

### Methods
- **public override void InitializeOnce()**

	*Initializes the account creation system and registers the broadcast handler for account creation requests.*

- **public override void Destroying()**

	*Cleans up the account creation system and unregisters the broadcast handler for account creation requests.*

- **private void OnServerCreateAccountBroadcastReceived(NetworkConnection conn, CreateAccountBroadcast msg, Channel channel)**

	*Handles broadcast to create a new account. Decrypts credentials, validates them, and attempts account creation in the database. Broadcasts the authentication result to the client.*
	*Parameters:*
		- *NetworkConnection conn: Network connection of the client.*
		- *CreateAccountBroadcast msg: Message containing encrypted credentials.*
		- *Channel channel: Network channel used for the broadcast.*

---

## Basic Usage

### Setup
1. Attach `AccountCreationSystem` to the login server and ensure it is initialized before accepting account creation requests.
2. The system will automatically handle incoming account creation broadcasts from clients.
3. Credentials are decrypted and validated before attempting to create the account in the database.

### Example
```csharp
// Example 1: Initialization
accountCreationSystem.InitializeOnce();

// Example 2: Cleanup on shutdown
accountCreationSystem.Destroying();
```
---

## Best Practices

- Always validate and sanitize credentials before creating accounts.
- Ensure encryption data is available for each connection before processing requests.
- Clean up broadcast handlers on shutdown to prevent resource leaks.
- Use secure cryptographic operations for all credential handling.
