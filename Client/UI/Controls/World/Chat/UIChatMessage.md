## Description
A UI component for displaying a single chat message in the FishMMO client. Shows the chat channel, character name, and message text. Intended to be used as part of the chat UI to display messages from various channels and players.

---

## API Access

### Fields
- **public ChatChannel Channel**

	*The chat channel this message belongs to (e.g., System, Local, Party).* 

- **public TMP_Text CharacterName**

	*The label displaying the character name who sent the message.*

- **public TMP_Text Text**

	*The label displaying the chat message text.*

---

## Basic Usage

### Setup
1. Attach `UIChatMessage` to a chat message UI GameObject in the Unity Editor.
2. Assign the `CharacterName` and `Text` fields in the Inspector.
3. Set the `Channel` field to indicate which chat channel the message belongs to.

### Example
```csharp
// Example usage in a MonoBehaviour
public UIChatMessage chatMessage;

void ShowMessage(string sender, string message, ChatChannel channel) {
    chatMessage.CharacterName.text = sender;
    chatMessage.Text.text = message;
    chatMessage.Channel = channel;
}
```

---

## Best Practices

- Always assign the `CharacterName` and `Text` in the Inspector to avoid null reference errors.
- Set the `Channel` field to help filter or color messages by channel.
- Use this component as part of a chat message list or scroll view for best results.
