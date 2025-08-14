# NamingSystem Tutorial

## Introduction

`NamingSystem` is a server-side component in FishMMO-Unity responsible for resolving names and IDs for characters and guilds. It handles client requests to look up names by ID or IDs by name, checks local caches, and falls back to database queries as needed. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing naming resolution in your MMO server.

---

## Features

- Registers and handles naming and reverse naming requests from clients
- Resolves character and guild names by ID, and IDs by name
- Checks local server caches for fast lookups, falls back to database queries
- Broadcasts resolved names and IDs back to clients
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `NamingSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers handlers for naming and reverse naming broadcasts from clients.
- On destruction (`Destroying()`), it unregisters the handlers to prevent memory leaks.

---

### Naming Resolution Flow
- **Name by ID:** Handles `NamingBroadcast` requests, checks local cache for character/guild name, falls back to database if not found, and broadcasts the result to the client.
- **ID by Name:** Handles `ReverseNamingBroadcast` requests, checks local cache for character ID, falls back to database if not found, and broadcasts the result to the client.

---

### Key Methods
- `InitializeOnce()`: Registers naming and reverse naming broadcast handlers.
- `Destroying()`: Unregisters handlers for cleanup.
- `OnServerNamingBroadcastReceived()`: Handles name-by-ID requests.
- `OnServerReverseNamingBroadcastReceived()`: Handles ID-by-name requests.
- `SendNamingBroadcast()`, `SendReverseNamingBroadcast()`: Broadcast resolved data to clients.

---

## Customization & Extension

- **Additional Types:** Extend to support more naming types (e.g., parties, alliances).
- **Caching:** Optimize or extend caching strategies for performance.
- **Events/Logging:** Add events or logs for naming lookups and resolutions.

---

## Best Practices

- Always check local caches before querying the database for performance.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test naming resolution with various edge cases (missing names, duplicate IDs, etc.).