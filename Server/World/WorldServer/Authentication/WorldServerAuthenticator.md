## Description
Authenticator for world server connections, allowing clients to connect with basic password authentication. Handles player limit enforcement and world assignment on login, ensuring only valid and available users are allowed to join the world server in FishMMO.

---

## API Access

### Fields
- **public uint MaxPlayers**

	*Maximum number of players allowed to connect to the world server.*

### Methods
- **internal override ClientAuthenticationResult TryLogin(NpgsqlDbContext dbContext, ClientAuthenticationResult result, string username)**

	*Attempts to authenticate a client login and assign the character to the world server. Returns a result indicating success, failure, or server full.*
	*dbContext: NpgsqlDbContext - Database context for authentication queries.*
	*result: ClientAuthenticationResult - Initial authentication result.*
	*username: string - Username of the client attempting to log in.*
	*Returns: ClientAuthenticationResult - Indicates the outcome of the authentication attempt.*

---

## Basic Usage

### Setup
1. Requires FishMMO server infrastructure, a configured database, and the `WorldServerAuthenticator` attached to the world server.
2. Set the `MaxPlayers` field as needed to control server capacity.
3. Ensure the world server and database services are properly initialized before accepting connections.
4. The authenticator will be invoked automatically during client login attempts.

### Example
```csharp
// Example 1: Setting up WorldServerAuthenticator
// Attach WorldServerAuthenticator to the world server and configure MaxPlayers.

worldServerAuthenticator.MaxPlayers = 2000;

// Example 2: Handling a login attempt
// The TryLogin method is called internally during authentication.
// No manual invocation is required in typical usage.
```
---

## Best Practices

- Set MaxPlayers according to server hardware and expected player load.
- Ensure database connectivity and integrity before allowing logins.
- Handle ClientAuthenticationResult.ServerFull gracefully on the client side to inform users when the server is at capacity.
- Keep authentication logic secure and avoid exposing sensitive information in error messages.
