# ChatSystem Tutorial

## Introduction

`ChatSystem` is a server-side component in FishMMO-Unity responsible for managing in-game chat, including message broadcasting, rate limiting, channel handling, and database synchronization. It processes chat messages from clients, polls the database for new messages, and ensures all chat activity is distributed to the appropriate players and channels. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing chat logic in your MMO server.

---

## Features

- Registers and handles chat broadcasts from clients
- Supports multiple chat channels and commands
- Polls the database for new chat messages and processes them
- Broadcasts messages to clients and external services (e.g., Discord)
- Enforces message length and rate limits
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `ChatSystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers chat broadcast handlers and channel commands.
- On destruction (`Destroying()`), it unregisters handlers and cleans up resources.

---

### Chat Flow
- **Receiving Messages:** Handles `ChatBroadcast` messages from clients, validates, and processes them.
- **Polling Database:** Periodically polls the database for new chat messages and broadcasts them to clients.
- **Channel Handling:** Supports multiple chat channels (e.g., global, local, party, guild, Discord) and custom commands.
- **Rate Limiting:** Enforces message length and rate limits to prevent spam.

---

### Key Methods
- `InitializeOnce()`: Registers chat handlers and channel commands.
- `Destroying()`: Unregisters handlers for cleanup.
- `LateUpdate()`: Polls the database for new messages and processes them.
- `FetchChatMessages()`: Retrieves new chat messages from the database.
- `ProcessChatMessages(List<ChatEntity>)`: Broadcasts messages to the appropriate channels and clients.
- `GetChannelCommand(ChatChannel)`: Retrieves the command handler for a specific channel.

---

## Customization & Extension

- **Channels:** Add or modify chat channels and their associated commands.
- **Moderation:** Integrate moderation tools, filters, or logging for chat activity.
- **External Services:** Extend to broadcast messages to external services (e.g., Discord, webhooks).

---

## Best Practices

- Always enforce message length and rate limits to prevent spam and abuse.
- Unregister all event handlers on destruction to avoid memory leaks.
- Test chat functionality with various edge cases (high volume, multiple channels, etc.).