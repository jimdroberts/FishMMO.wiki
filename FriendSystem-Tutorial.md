# FriendSystem Tutorial

## Introduction

`FriendSystem` is a server-side component in FishMMO-Unity responsible for managing player friend lists, including adding and removing friends, validating requests, and synchronizing changes with the database and client. It ensures friend actions are secure, prevents invalid operations, and keeps the player's friend list up to date. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing friend management in your MMO server.

---

## Features

- Registers and handles friend add and remove requests from clients
- Validates friend actions (max friends, self-friending, etc.)
- Synchronizes friend list changes with the database
- Broadcasts updates to clients for real-time UI feedback
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `FriendSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers handlers for friend add and remove broadcasts from clients.
- On destruction (`Destroying()`), it unregisters the handlers to prevent memory leaks.

---

### Friend Management Flow
- **Add Friend:** Handles add requests, validates the action, updates the database, and notifies the client.
- **Remove Friend:** Handles remove requests, validates the action, updates the database, and notifies the client.

---

### Key Methods
- `InitializeOnce()`: Registers friend add and remove broadcast handlers.
- `Destroying()`: Unregisters handlers for cleanup.
- `OnServerFriendAddNewBroadcastReceived()`: Handles friend add requests.
- `OnServerFriendRemoveBroadcastReceived()`: Handles friend remove requests.

---

## Customization & Extension

- **Friend Limits:** Adjust the `MaxFriends` field to control the maximum number of friends per character.
- **Validation:** Add custom validation for friend actions (e.g., block lists, mutual consent).
- **Events/Logging:** Add events or logs for friend list changes and actions.

---

## Best Practices

- Always validate friend actions to prevent abuse or invalid operations.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test friend management with various edge cases (max friends, self-friending, etc.).