## Description
`LoginServerAuthenticator` is the server-side authenticator for the login server in FishMMO. It manages the authentication handshake, SRP verification, and secure communication setup for client connections.

---

## API Access

### Fields
- **public NpgsqlDbContextFactory NpgsqlDbContextFactory { get; set; }**

	*Factory for creating PostgreSQL database contexts. Used to access account and character data during authentication.*

### Events
- **public override event Action<NetworkConnection, bool> OnAuthenticationResult**

	*Event triggered when server authentication completes for a client connection. Subscribe to handle post-authentication logic.*

- **public event Action<NetworkConnection, bool> OnClientAuthenticationResult**

	*Event triggered when client authentication completes. Used for custom client-side authentication result handling.*

### Methods
- **public override void InitializeOnce(NetworkManager networkManager)**

	*Initializes the authenticator and registers broadcast handlers for client authentication steps.*
	*Parameters:*
		- *NetworkManager networkManager: The network manager instance.*

- **internal void OnServerClientHandshakeReceived(NetworkConnection conn, ClientHandshake msg, Channel channel)**

	*Handles the initial handshake broadcast from a client, sets up encryption for the connection.*
	*Parameters:*
		- *NetworkConnection conn: The network connection.*
		- *ClientHandshake msg: The handshake message containing the client's public key.*
		- *Channel channel: The network channel used.*

- **internal void OnServerSrpVerifyBroadcastReceived(NetworkConnection conn, SrpVerifyBroadcast msg, Channel channel)**

	*Handles the SrpVerify broadcast from a client, verifies credentials and manages authentication state.*
	*Parameters:*
		- *NetworkConnection conn: The network connection.*
		- *SrpVerifyBroadcast msg: The SrpVerify broadcast message.*
		- *Channel channel: The network channel used.*

- **internal void OnServerSrpProofBroadcastReceived(NetworkConnection conn, SrpProofBroadcast msg, Channel channel)**

	*Handles the SrpProof broadcast from a client, validates proof and finalizes authentication.*
	*Parameters:*
		- *NetworkConnection conn: The network connection.*
		- *SrpProofBroadcast msg: The SrpProof broadcast message.*
		- *Channel channel: The network channel used.*

- **public virtual void OnAuthentication(NetworkConnection conn, bool authenticated)**

	*Invokes the authentication result event for a connection.*
	*Parameters:*
		- *NetworkConnection conn: The network connection.*
		- *bool authenticated: True if authentication succeeded, false otherwise.*

- **internal virtual ClientAuthenticationResult TryLogin(NpgsqlDbContext dbContext, ClientAuthenticationResult result, string username)**

	*Attempts to complete login authentication for a user. Override for custom logic.*
	*Parameters:*
		- *NpgsqlDbContext dbContext: Database context for account lookup.*
		- *ClientAuthenticationResult result: Initial authentication result.*
		- *string username: Username to authenticate.*
	*Returns: Final authentication result.*

---

## Basic Usage

### Setup
1. Assign an `NpgsqlDbContextFactory` to the authenticator for database access.
2. Call `InitializeOnce` with the network manager to register authentication handlers.
3. Handle authentication events to manage post-authentication logic.

### Example
```csharp
// Example 1: Initializing the authenticator
loginServerAuthenticator.NpgsqlDbContextFactory = dbContextFactory;
loginServerAuthenticator.InitializeOnce(networkManager);

// Example 2: Handling authentication result
loginServerAuthenticator.OnAuthenticationResult += (conn, success) => {
    if (success) {
        // Grant access
    } else {
        // Deny access
    }
};
```
---

## Best Practices

- Always clean up account data on connection stop to prevent resource leaks.
- Use secure cryptographic operations for all authentication steps.
- Override `TryLogin` for custom authentication logic as needed.
- Handle all authentication events to manage client state and security.
