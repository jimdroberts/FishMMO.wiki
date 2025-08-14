# GuildSystem Tutorial

## Introduction

`GuildSystem` is a server-side component in FishMMO-Unity responsible for managing guilds, including creation, invitations, membership, ranks, and updates. It handles all guild-related broadcasts, synchronizes guild data with the database, and ensures real-time updates for all online members. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing guild logic in your MMO server.

---

## Features

- Registers and handles all guild-related broadcasts (create, invite, accept, decline, leave, remove, change rank)
- Tracks online guild members and pending invitations
- Supports chat commands for guild actions (e.g., /gi, /ginvite)
- Periodically polls the database for guild updates and processes them
- Synchronizes guild data and membership with the database
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `GuildSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers all guild-related broadcast handlers and chat commands, and subscribes to character connect/disconnect events.
- On destruction (`Destroying()`), it unregisters handlers and unsubscribes from events to prevent memory leaks.

---

### Guild Management Flow
- **Create Guild:** Handles creation requests, validates input, updates the database, and notifies members.
- **Invite/Accept/Decline:** Manages invitations, tracks pending invites, and updates membership on acceptance or decline.
- **Leave/Remove/Change Rank:** Handles membership changes, updates the database, and notifies affected members.
- **Polling Updates:** Periodically polls the database for guild updates and processes them for online members.

---

### Key Methods
- `InitializeOnce()`: Registers all guild broadcast handlers and chat commands.
- `Destroying()`: Unregisters handlers and unsubscribes from events for cleanup.
- `LateUpdate()`: Polls the database for guild updates and processes them.
- `OnServerGuildCreateBroadcastReceived()`, `OnServerGuildInviteBroadcastReceived()`, etc.: Handle all guild-related actions.
- `FetchGuildUpdates()`, `ProcessGuildUpdates()`: Manage periodic guild data synchronization.

---

## Customization & Extension

- **Guild Limits:** Adjust `MaxGuildSize` and `MaxGuildNameLength` as needed.
- **Ranks & Permissions:** Extend rank and permission logic for advanced guild features.
- **Events/Logging:** Add events or logs for guild actions and changes.

---

## Best Practices

- Always validate guild actions and membership changes to prevent abuse.
- Unregister all event handlers on destruction to avoid memory leaks.
- Test guild management with various edge cases (full guilds, duplicate names, rapid changes, etc.).