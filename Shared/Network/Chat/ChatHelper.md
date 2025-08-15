## Description
Static helper class for chat-related functionality in FishMMO. Handles chat command parsing, channel mapping, message sanitization, and provides APIs for managing chat commands and channels. It is central to the chat system, enabling extensible command handling and safe message processing.

---

## API Access

### Fields
- **public const string GUILD_ERROR_TARGET_IN_GUILD**

	*Error code for when the target is already in a guild.*

- **public const string PARTY_ERROR_TARGET_IN_PARTY**

	*Error code for when the target is already in a party.*

- **public const string TELL_RELAYED**

	*Code for relayed tell messages.*

- **public const string TELL_ERROR_MESSAGE_SELF**

	*Error code for sending a tell message to oneself.*

- **public const string TARGET_OFFLINE**

	*Error code for when the target is offline.*

### Properties
- **public static Dictionary<string, ChatCommand> Commands**

	*Dictionary mapping command strings to their corresponding ChatCommand delegates.*

- **public static Dictionary<ChatChannel, ChatCommandDetails> ChatChannelCommands**

	*Dictionary mapping chat channels to their command details.*

### Methods
- **public static void InitializeOnce(Func<ChatChannel, ChatCommand> onGetChannelCommand)**

	*Initializes chat channel commands once, mapping each channel to its command function.*
	*onGetChannelCommand: Function to get the command delegate for each channel.*

- **public static void AddCommands(Dictionary<string, ChatCommand> commands)**

	*Adds new chat commands to the Commands dictionary.*
	*commands: Dictionary of command strings and their delegates.*

- **internal static void AddChatCommandDetails(List<string> commands, ChatCommandDetails details)**

	*Adds chat command details for a list of command strings, mapping them to a channel and function.*
	*commands: List of command strings.*
	*details: Details containing channel and function.*

- **public static ChatCommand ParseChatChannel(ChatChannel channel)**

	*Gets the chat command delegate for a given chat channel.*
	*channel: Chat channel to parse.*
	*Returns: ChatCommand delegate if found, otherwise null.*

- **public static bool TryParseCommand(string cmd, IPlayerCharacter sender, ChatBroadcast msg)**

	*Attempts to parse and execute a chat command by its string.*
	*cmd: Command string to parse.*
	*sender: Sender character.*
	*msg: Chat message broadcast.*
	*Returns: True if the command was found and executed, otherwise false.*

- **public static bool TryParseChatCommand(string cmd, out ChatCommandDetails commandDetails)**

	*Attempts to parse a chat command and get its details. If not found, defaults to the /say channel.*
	*cmd: Command string to parse.*
	*commandDetails: Output details for the command.*
	*Returns: True if the command was found or /say channel is available, otherwise false.*

- **public static string GetCommandAndTrim(ref string text)**

	*Attempts to get the command from the text. If no commands are found it returns an empty string. Modifies the input text to remove the command.*
	*text: Reference to the input text.*
	*Returns: Command string if found, otherwise empty string.*

- **public static string GetWordAndTrimmed(string text, out string trimmed)**

	*Attempts to get and remove the first single space-separated word from the rest of the text. If no targets are found it returns an empty string.*
	*text: Input text to parse.*
	*trimmed: Output text with the first word removed.*
	*Returns: First word if found, otherwise empty string.*

- **public static string Sanitize(string message)**

	*Attempts to sanitize a chat message by removing any Unity Rich Text formatting tags.*
	*message: Input chat message.*
	*Returns: Sanitized message with formatting removed.*

---

## Basic Usage

### Setup
1. Ensure all dependencies (e.g., ChatChannel, ChatCommand, IPlayerCharacter, ChatBroadcast) are available.
2. Call `ChatHelper.InitializeOnce` with a function that returns a ChatCommand for each channel.
3. Add custom commands using `ChatHelper.AddCommands` if needed.
4. Use `ChatHelper.Sanitize` to clean messages before display or storage.

### Example
```csharp
// Example 1: Registering and using a custom chat command

// Define a custom command function
bool MyCommand(IPlayerCharacter character, ChatBroadcast msg) {
    // Custom logic here
    return true;
}

// Register the command
ChatHelper.AddCommands(new Dictionary<string, ChatCommand> {
    { "/mycmd", MyCommand }
});

// Example 2: Sanitizing a chat message
string rawMessage = "<b>Hello</b> <color=red>World</color>";
string cleanMessage = ChatHelper.Sanitize(rawMessage);
// cleanMessage == "Hello World"
```
---

## Best Practices

- Always sanitize user input before displaying or storing chat messages.
- Register all commands at startup to avoid runtime errors.
- Use descriptive command names and document their behavior.
- Handle null checks for delegates and dictionary lookups to prevent exceptions.
