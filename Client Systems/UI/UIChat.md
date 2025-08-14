# UIChat Tutorial

## Introduction

`UIChat` is a Unity UI component that manages the in-game chat interface in the FishMMO-Unity client. It supports multiple chat channels, tabs, message rate limiting, and integrates with the networked chat system. This tutorial explains its features, usage, extension points, and best practices for customizing the chat UI.

---

## Features

- Supports multiple chat channels (say, world, region, party, guild, tell, trade, system, discord)
- Tabbed chat interface with customizable tabs
- Color-coded messages per channel
- Message rate limiting and repeat message control
- Welcome message and channel command display
- Networked chat message handling and broadcast integration
- Dynamic creation and removal of chat messages and tabs

## Usage

### Initialization
- Attach `UIChat` to your chat panel in the Unity UI.
- On starting (`OnStarting`), initializes chat tabs, displays the welcome message, and shows available channel commands.
- On client set (`OnClientSet`), registers for chat broadcasts.
- On client unset (`OnClientUnset`), unregisters from chat broadcasts.

---

### User Interaction
- **Chat Tabs:** Users can switch between tabs, rename, or add new tabs.
- **Message Input:** Users can type and send messages to different channels using commands or UI controls.
- **Message Display:** Messages are color-coded by channel and grouped by sender/channel.
- **Rate Limiting:** Message sending can be rate-limited to prevent spam.

---

### Key Methods
- `OnStarting()`: Initializes tabs, welcome message, and channel commands.
- `OnClientSet()` / `OnClientUnset()`: Register/unregister for chat broadcasts.
- `Update()`: Handles chat input and message validation.
- `EnableChatInput()`: Enables chat input when appropriate.
- `InstantiateChatMessage(...)`: Creates and displays a new chat message.
- `OnClientChatBroadcastReceived(...)`: Handles incoming chat messages from the server.

---

## Customization & Extension

- **UI Styling:** Customize the layout, message prefabs, and tab appearance to match your game's theme.
- **Channel Logic:** Add new channels or commands by extending the channel command map.
- **Message Filtering:** Implement message filtering or moderation features.
- **Tab Management:** Add features for tab management, such as closing or reordering tabs.

---

## Best Practices

- Use color coding and grouping to keep chat readable and organized.
- Rate limit messages to prevent spam and abuse.
- Keep chat UI logic modular for easier maintenance and extension.
- Test with various message volumes and edge cases (long messages, rapid messages, etc.).