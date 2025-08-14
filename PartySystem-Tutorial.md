# PartySystem Tutorial

## Introduction

`PartySystem` is a server-side component in FishMMO-Unity responsible for managing parties, including creation, invitations, membership, ranks, and updates. It handles all party-related broadcasts, synchronizes party data with the database, and ensures real-time updates for all online members. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing party logic in your MMO server.

---

## Features

- Registers and handles all party-related broadcasts (create, invite, accept, decline, leave, remove, change rank)
- Tracks online party members and pending invitations
- Supports chat commands for party actions (e.g., /pi, /invite)
- Periodically polls the database for party updates and processes them
- Synchronizes party data and membership with the database
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `PartySystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers all party-related broadcast handlers and chat commands, and subscribes to character connect/disconnect events.
- On destruction (`Destroying()`), it unregisters handlers and unsubscribes from events to prevent memory leaks.

---

### Party Management Flow
- **Create Party:** Handles creation requests, validates input, updates the database, and notifies members.
- **Invite/Accept/Decline:** Manages invitations, tracks pending invites, and updates membership on acceptance or decline.
- **Leave/Remove/Change Rank:** Handles membership changes, updates the database, and notifies affected members.
- **Polling Updates:** Periodically polls the database for party updates and processes them for online members.

---

### Key Methods
- `InitializeOnce()`: Registers all party broadcast handlers and chat commands.
- `Destroying()`: Unregisters handlers and unsubscribes from events for cleanup.
- `LateUpdate()`: Polls the database for party updates and processes them.
- `OnServerPartyCreateBroadcastReceived()`, `OnServerPartyInviteBroadcastReceived()`, etc.: Handle all party-related actions.
- `FetchPartyUpdates()`, `ProcessPartyUpdates()`: Manage periodic party data synchronization.

---

## Customization & Extension

- **Party Limits:** Adjust `MaxPartySize` as needed.
- **Ranks & Permissions:** Extend rank and permission logic for advanced party features.
- **Events/Logging:** Add events or logs for party actions and changes.

---

## Best Practices

- Always validate party actions and membership changes to prevent abuse.
- Unregister all event handlers on destruction to avoid memory leaks.
- Test party management with various edge cases (full parties, duplicate invites, rapid changes, etc.).