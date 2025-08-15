## Description
Defines a broadcast structure for transmitting chat messages, including the chat channel, sender ID, and message text. Used for networked communication of chat events between client and server.

---

## API Access

### Fields
- **public struct ChatBroadcast : IBroadcast**

	*Broadcast for transmitting a chat message. Contains the chat channel, sender ID, and message text.*
    - *ChatChannel Channel: Channel where the message is sent (e.g., global, party, guild).*\n    - *long SenderID: Unique ID of the sender character.*
    - *string Text: Text content of the chat message.*

---

## Basic Usage

### Setup
1. Use this broadcast struct to send and receive chat messages between client and server.
2. Populate the fields as required for each chat message.

### Example
```csharp
// Example: Sending a chat message
ChatBroadcast chat = new ChatBroadcast {
    Channel = ChatChannel.Global,
    SenderID = 12345,
    Text = "Hello, world!"
};
networkManager.ClientManager.Broadcast(chat);
```
---

## Best Practices

- Always validate chat message content and channel before broadcasting.
- Use the appropriate chat channel for each message type.
- Keep chat logic modular and well-documented for maintainability.
- Use the provided broadcast struct for clear, type-safe network communication.
