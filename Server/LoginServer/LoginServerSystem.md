## Description
`LoginServerSystem` handles the database heartbeat and registration for the login server in FishMMO. It manages server state, registers the server in the database, and periodically sends heartbeat pulses to indicate activity.

---

## API Access

### Fields
- **private LocalConnectionState serverState**

	*Current connection state of the server.*

- **private long id**

	*Unique ID of this login server instance.*

- **private float pulseRate**

	*Interval in seconds between database heartbeat pulses.*

- **private float nextPulse**

	*Time remaining until the next database heartbeat pulse.*

### Properties
- **public long ID { get; }**

	*Gets the unique ID of this login server instance.*

### Methods
- **public override void InitializeOnce()**

	*Initializes the login server system, registers event handlers, and adds the server to the database.*

- **public override void Destroying()**

	*Cleans up the login server system. (No-op)*

- **private void ServerManager_OnServerConnectionState(ServerConnectionStateArgs args)**

	*Handles changes in the server's connection state.*
	*Parameters:*
		- *ServerConnectionStateArgs args: Arguments containing the new connection state.*

- **void LateUpdate()**

	*Unity LateUpdate callback. Periodically sends heartbeat pulses to the database to indicate server activity.*

---

## Basic Usage

### Setup
1. Attach `LoginServerSystem` to the login server and ensure it is initialized before starting the server.
2. The system will automatically register the server in the database and send heartbeat pulses.
3. Use the `ID` property to access the unique server ID if needed.

### Example
```csharp
// Example 1: Initialization
loginServerSystem.InitializeOnce();

// Example 2: Accessing the server ID
long serverId = loginServerSystem.ID;
```
---

## Best Practices

- Ensure the database context is available before initializing the system.
- Use heartbeat pulses to keep the server's status up to date in the database.
- Register event handlers for server state changes to manage server lifecycle effectively.
