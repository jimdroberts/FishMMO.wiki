## Description
Character friend controller. Manages the player's friend list and handles friend-related network events.

---

## API Access

### Fields
- **public event Action<long, bool> OnAddFriend**

	*Event invoked when a friend is added. Parameters: friend ID, online status.*

- **public event Action<long> OnRemoveFriend**

	*Event invoked when a friend is removed. Parameter: friend ID.*

- **public HashSet<long> Friends { get; private set; }**

	*Set of friend IDs for this character.*

### Methods
- **public override void OnAwake()**

	*Initializes the friend list when the component awakens.*

- **public override void ResetState(bool asServer)**

	*Resets the friend list state, clearing all friends.*
	*asServer (bool): True if called on the server.*

- **public void AddFriend(long friendID)**

	*Adds a friend by ID if not already present.*
	*friendID (long): The ID of the friend to add.*

- **public override void OnStartCharacter()**

	*Registers client-side event handlers for friend-related network events when the character starts (client only).* 

- **public override void OnStopCharacter()**

	*Unregisters client-side event handlers for friend-related network events when the character stops (client only).* 

- **public void OnClientFriendAddBroadcastReceived(FriendAddBroadcast msg, Channel channel)**

	*Handles adding a single friend from a network broadcast.*
	*msg (FriendAddBroadcast): The broadcast message.*
	*channel (Channel): The network channel.*

- **public void OnClientFriendAddMultipleBroadcastReceived(FriendAddMultipleBroadcast msg, Channel channel)**

	*Handles adding multiple friends from a network broadcast.*
	*msg (FriendAddMultipleBroadcast): The broadcast message.*
	*channel (Channel): The network channel.*

- **public void OnClientFriendRemoveBroadcastReceived(FriendRemoveBroadcast msg, Channel channel)**

	*Handles removing a friend from a network broadcast.*
	*msg (FriendRemoveBroadcast): The broadcast message.*
	*channel (Channel): The network channel.*

---

## Basic Usage

### Setup
1. Attach FriendController to a character GameObject.
2. The Friends set will be initialized automatically on awake.
3. Use AddFriend to add friends by their ID.
4. Network events will update the friend list and fire events as needed.

### Example
```csharp
// Example 1: Adding a friend
friendController.AddFriend(1234567890L);

// Example 2: Handling friend added event
friendController.OnAddFriend += (id, online) => {
    Debug.Log($"Friend {id} is now {(online ? "online" : "offline")}");
};

// Example 3: Handling friend removed event
friendController.OnRemoveFriend += id => {
    Debug.Log($"Friend {id} was removed");
};
```
---

## Best Practices

- Always use AddFriend to add friends to ensure duplicates are not added.
- Subscribe to OnAddFriend and OnRemoveFriend to update UI or trigger gameplay logic.
- Clear the Friends set on reset to avoid stale data.
- Use network broadcasts to keep the friend list in sync across clients and server.
