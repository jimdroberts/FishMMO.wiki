# LoginServerSystem Tutorial

## Introduction

`LoginServerSystem` is a server-side component in FishMMO-Unity responsible for managing the login server's presence and heartbeat in the database. It ensures the login server is registered, tracks its connection state, and periodically updates the database to indicate server activity. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing login server management in your MMO infrastructure.

---

## Features

- Registers the login server in the database on startup
- Tracks the server's connection state
- Periodically sends heartbeat pulses to the database to indicate server activity
- Handles server connection state changes via event handlers
- Provides a unique server ID for identification

## Usage

### Initialization
- `LoginServerSystem` is typically attached to the login server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers the server in the database and subscribes to connection state events.
- The unique server ID is stored and used for heartbeat pulses.

---

### Heartbeat Logic
- In `LateUpdate()`, if the server is started, the system decrements a timer and, when it reaches zero, sends a heartbeat pulse to the database using `LoginServerService.Pulse`.
- The pulse interval is controlled by the `pulseRate` field (default 5 seconds).
- The server's connection state is updated via the `ServerManager_OnServerConnectionState` event handler.

---

### Key Methods
- `InitializeOnce()`: Registers the server, subscribes to events, and stores the server ID.
- `LateUpdate()`: Periodically sends heartbeat pulses to the database.
- `ServerManager_OnServerConnectionState(ServerConnectionStateArgs)`: Updates the internal connection state.

---

## Customization & Extension

- **Pulse Interval:** Adjust the `pulseRate` field to change the heartbeat frequency.
- **Server Metadata:** Extend registration logic to include more server metadata (e.g., region, capacity).
- **Monitoring:** Add logging or monitoring hooks for server health and activity.

---

## Best Practices

- Always ensure the login server is registered in the database before accepting connections.
- Use heartbeat pulses to monitor server health and detect failures.
- Unsubscribe from events and clean up resources as needed on shutdown.