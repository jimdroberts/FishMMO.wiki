## Description
Enum representing the different chat channels available in the game. Used to specify the channel for chat messages and filter communication accordingly.

---

## API Access

### Fields
- **public enum ChatChannel : byte**

	*Enum representing the different chat channels available in the game.*
    - *Say: Local chat, visible to nearby players.*
    - *World: Global chat, visible to all players in the world.*
    - *Region: Region chat, visible to players in the same region.*
    - *Party: Party chat, visible to party members.*
    - *Guild: Guild chat, visible to guild members.*
    - *Tell: Private message (tell) between two players.*
    - *Trade: Trade chat, for trading-related messages.*
    - *System: System messages, such as notifications or alerts.*
    - *Command: Command channel, for entering game commands.*
    - *Discord: Discord integration channel.*

---

## Basic Usage

### Setup
1. Use this enum to specify the chat channel for each chat message.
2. Assign the appropriate value based on the desired communication scope.

### Example
```csharp
// Example: Sending a message to the world channel
ChatBroadcast chat = new ChatBroadcast {
    Channel = ChatChannel.World,
    SenderID = 12345,
    Text = "Welcome to the world!"
};
networkManager.ClientManager.Broadcast(chat);
```
---

## Best Practices

- Always use the correct chat channel for the intended audience.
- Filter incoming messages by channel to display them in the appropriate UI section.
- Keep the enum values synchronized between client and server for consistency.
