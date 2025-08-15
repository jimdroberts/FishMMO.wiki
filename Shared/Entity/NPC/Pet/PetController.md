## Description
Controller for managing pet entities attached to a character. Handles pet state, network broadcasts, and event invocation in FishMMO.

---

## API Access

### Fields
- **public Pet Pet { get; set; }**

	*The pet instance managed by this controller.*

### Methods
- **public override void ResetState(bool asServer)**

	*Resets the controller's state, clearing the pet reference.*
    *Parameters:*
    - `asServer` (bool): Whether the reset is performed on the server.*

- **public override void OnStartCharacter()**

	*Called when the character starts. Registers broadcast listeners for pet add/remove events if owner.*

- **public override void OnStopCharacter()**

	*Called when the character stops. Unregisters broadcast listeners for pet add/remove events if owner.*

- **public void OnClientPetAddBroadcastReceived(PetAddBroadcast msg, Channel channel)**

	*Handles the broadcast when a pet is added. Sets the pet reference and invokes the OnPetSummoned event.*
    *Parameters:*
    - `msg` (PetAddBroadcast): The broadcast message containing the pet ID.
    - `channel` (Channel): The network channel.*

- **public void OnClientPetRemoveBroadcastReceived(PetRemoveBroadcast msg, Channel channel)**

	*Handles the broadcast when a pet is removed. Clears the pet reference and invokes the OnPetDestroyed event.*
    *Parameters:*
    - `msg` (PetRemoveBroadcast): The broadcast message for pet removal.
    - `channel` (Channel): The network channel.*

---

## Basic Usage

### Setup
1. Attach the `PetController` component to a character GameObject.
2. Ensure the character can own and manage a `Pet` instance.
3. Use the provided methods to handle pet add/remove events and manage pet state.

### Example
```csharp
// Example 1: Resetting the pet controller state
petController.ResetState(true);

// Example 2: Handling pet add/remove broadcasts (client-side)
petController.OnClientPetAddBroadcastReceived(msg, channel);
petController.OnClientPetRemoveBroadcastReceived(msg, channel);
```

---

## Best Practices

- Always clear the `Pet` reference when resetting or removing pets to avoid stale references.
- Register and unregister broadcast listeners only when the character is owned by the local client.
- Use the `OnPetSummoned` and `OnPetDestroyed` events to trigger additional game logic as needed.
- Ensure proper synchronization of pet state across the network for multiplayer consistency.
