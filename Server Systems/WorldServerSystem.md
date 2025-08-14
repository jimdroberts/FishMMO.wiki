# WorldServerSystem Tutorial

## Introduction

The `WorldServerSystem` is a foundational server-side component in FishMMO-Unity responsible for registering the world server with the database and maintaining its status through periodic heartbeat (pulse) updates. It tracks the server's connection state, manages its database ID, and ensures the server's character count and lock status are kept up to date for other systems and services.

---

## Features

- **Server Registration:** Registers the world server in the database on startup, including its name, address, port, character count, and lock status.
- **Heartbeat Updates:** Periodically sends heartbeat pulses to the database to update the server's status and character count.
- **Connection State Tracking:** Monitors the server's connection state and responds to changes.
- **Integration with Scene System:** Retrieves the current character count from the `WorldSceneSystem` for accurate reporting.

---

## Usage

### Initialization
- Call `InitializeOnce()` to:
  - Register the world server in the database if all required systems are available.
  - Subscribe to server connection state events.

---

### Heartbeat (Pulse) Updates
- The `LateUpdate()` method periodically checks if the server is running and, if so, sends a heartbeat pulse to the database with the current character count.
- The interval between pulses is controlled by the `pulseRate` field (default: 5 seconds).

---

### Connection State Handling
- The system listens for server connection state changes via `ServerManager_OnServerConnectionState()` and updates its internal state accordingly.

---

### Database ID Access
- The `ID` property exposes the database ID for this world server instance, which can be used by other systems for database operations.

---

## Customization & Extension

- **Pulse Rate:** Adjust the `pulseRate` field to change how frequently heartbeat updates are sent to the database.
- **Lock Status:** Modify the `locked` field to control whether the server is accepting new connections.
- **Event Hooks:** Extend or override event handlers for custom logic on server state changes or destruction.

---

## Best Practices

- Always ensure the database context is valid before performing operations.
- Register the world server only after all required systems (such as `WorldSceneSystem`) are initialized.
- Monitor logs for any issues with server registration or heartbeat updates.
- Cleanly handle server shutdown and destruction, even if no custom logic is currently implemented.