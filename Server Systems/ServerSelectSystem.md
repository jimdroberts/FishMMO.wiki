# ServerSelectSystem Tutorial

## Introduction

`ServerSelectSystem` is a server-side component in FishMMO-Unity responsible for handling world server list requests from clients. It queries the database for available world servers, applies idle timeout filtering, and broadcasts the list to clients for server selection. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing server selection logic in your MMO infrastructure.

---

## Features

- Registers and handles server list requests from clients
- Queries the database for available world servers
- Filters servers based on idle timeout to ensure only active servers are listed
- Broadcasts the filtered server list to clients
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `ServerSelectSystem` is typically attached to the login server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers a handler for `RequestServerListBroadcast` messages from clients.
- On destruction (`Destroying()`), it unregisters the handler to prevent memory leaks.

---

### Server List Flow
- When a client sends a `RequestServerListBroadcast`, the server:
  1. Queries the database for all world servers.
  2. Filters out servers that have been idle longer than the `IdleTimeout` (default 60 seconds).
  3. Broadcasts the filtered list to the client in a `ServerListBroadcast` message.

---

### Key Methods
- `InitializeOnce()`: Registers the server list broadcast handler.
- `Destroying()`: Unregisters the handler for cleanup.
- `OnServerRequestServerListBroadcastReceived(NetworkConnection, RequestServerListBroadcast, Channel)`: Handles the server list request, queries the database, and broadcasts the result.

---

## Customization & Extension

- **Idle Timeout:** Adjust the `IdleTimeout` field to control how long a server can be idle before being excluded from the list.
- **Server Filtering:** Add custom filtering logic (e.g., by region, capacity, or status).
- **Events/Logging:** Add events or logs for server list requests and responses.

---

## Best Practices

- Always filter out inactive or unreachable servers to provide a reliable server list to clients.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test server selection with various server states and edge cases (no servers, all idle, etc.).