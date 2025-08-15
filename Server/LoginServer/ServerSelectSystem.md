## Description
`ServerSelectSystem` handles server list requests on the login server in FishMMO. It queries the database for available world servers and sends the list to the client.

---

## API Access

### Fields
- **public float IdleTimeout**

	*Idle timeout in seconds for world servers to be considered active.*

### Methods
- **public override void InitializeOnce()**

	*Initializes the server select system, registering broadcast handlers for server list requests.*

- **public override void Destroying()**

	*Cleans up the server select system, unregistering broadcast handlers for server list requests.*

- **private void OnServerRequestServerListBroadcastReceived(NetworkConnection conn, RequestServerListBroadcast msg, Channel channel)**

	*Handles broadcast to request the list of available world servers, queries the database and sends the list to the client.*
	*Parameters:*
		- *NetworkConnection conn: Network connection of the client.*
		- *RequestServerListBroadcast msg: Message requesting the server list.*
		- *Channel channel: Network channel used for the broadcast.*

---

## Basic Usage

### Setup
1. Attach `ServerSelectSystem` to the login server and ensure it is initialized before accepting server list requests.
2. The system will automatically handle incoming server list broadcasts from clients.
3. The list of available world servers is queried from the database and sent to the client.

### Example
```csharp
// Example 1: Initialization
serverSelectSystem.InitializeOnce();

// Example 2: Cleanup on shutdown
serverSelectSystem.Destroying();
```
---

## Best Practices

- Set an appropriate `IdleTimeout` to filter out inactive world servers.
- Clean up broadcast handlers on shutdown to prevent resource leaks.
- Ensure secure and consistent logic for server list management and broadcasting.
