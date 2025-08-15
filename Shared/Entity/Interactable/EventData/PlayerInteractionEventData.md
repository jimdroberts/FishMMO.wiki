## Description
Event data for player interactions, such as talking to NPCs or interacting with objects. Contains information about the initiator, target, and type of interaction.

---

## API Access

### Fields
- **public GameObject Target { get; }**

	*The GameObject that was interacted with (e.g., the NPC or object).* 

- **public string InteractionType**

	*The type of interaction performed (e.g., "Talk", "Trade", "Attack").*

### Methods
- **public PlayerInteractionEventData(IPlayerCharacter initiator, GameObject target, string interactionType)**

	*Constructs a new PlayerInteractionEventData with the initiator, target, and interaction type.*
	*initiator (IPlayerCharacter): The player character who initiated the interaction.*
	*target (GameObject): The GameObject that was interacted with.*
	*interactionType (string): The type of interaction performed.*

- **public override string ToString()**

	*Returns a string representation of the event data for debugging/logging.*

---

## Basic Usage

### Setup
1. Create a new PlayerInteractionEventData instance when a player interacts with an object or NPC.
2. Pass the initiator, target, and interaction type to the constructor.
3. Use the event data in event systems or for logging/debugging.

### Example
```csharp
// Example 1: Creating event data for a player talking to an NPC
var eventData = new PlayerInteractionEventData(player, npcGameObject, "Talk");

// Example 2: Logging the event data
Debug.Log(eventData.ToString());
```
---

## Best Practices

- Always provide accurate initiator, target, and interaction type for clear event tracking.
- Use ToString for debugging and logging to quickly inspect event details.
- Extend or inherit from PlayerInteractionEventData for more specialized interaction events if needed.
