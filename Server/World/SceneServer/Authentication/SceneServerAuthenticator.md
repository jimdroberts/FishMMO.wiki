## Description
`SceneServerAuthenticator` is the authenticator for scene servers in FishMMO. It extends the login server authenticator and always returns a successful scene login result for authentication attempts.

---

## API Access

### Methods
- **internal override ClientAuthenticationResult TryLogin(NpgsqlDbContext dbContext, ClientAuthenticationResult result, string username)**

	*Executed when a player tries to login to the Scene Server. Always returns SceneLoginSuccess for scene server authentication.*
	*Parameters:*
		- *NpgsqlDbContext dbContext: Database context for authentication.*
		- *ClientAuthenticationResult result: Initial authentication result.*
		- *string username: Username of the player attempting login.*
	*Returns: SceneLoginSuccess result for successful authentication.*

---

## Basic Usage

### Setup
1. Attach `SceneServerAuthenticator` to the scene server and ensure it is initialized before accepting authentication requests.
2. The authenticator will automatically handle login attempts and always return a successful scene login result.

### Example
```csharp
// Example 1: Scene server authentication always succeeds
sceneServerAuthenticator.TryLogin(dbContext, result, username); // Returns SceneLoginSuccess
```
---

## Best Practices

- Use this authenticator only for scene servers where all authenticated clients should be allowed access.
- Override authentication logic if additional checks are required for scene server access.
- Ensure secure communication and validation at earlier authentication stages if needed.
