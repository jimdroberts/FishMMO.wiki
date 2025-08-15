## Description
Defines a set of broadcast structs for interacting with various in-game interactable objects in FishMMO, such as merchants, dungeon finders, ability crafters, and bankers. Each struct implements `IBroadcast` and carries the necessary data for networked interaction requests and responses.

---

## API Access

### Fields
- **public long InteractableID**

	*ID of the interactable object (used in multiple broadcasts).* 

- **public int TemplateID**

	*Template ID of the ability or merchant (used in AbilityCraftBroadcast and MerchantBroadcast).* 

- **public List<int> Events**

	*List of event IDs associated with the crafting process (AbilityCraftBroadcast only).* 

- **public int ID**

	*ID of the item to purchase (MerchantPurchaseBroadcast only).* 

- **public int Index**

	*Index of the item in the merchant's inventory (MerchantPurchaseBroadcast only).* 

- **public MerchantTabType Type**

	*Type of merchant tab (e.g., buy, sell) (MerchantPurchaseBroadcast only).* 

---

## Basic Usage

### Setup
1. Ensure all broadcast structs implement the `IBroadcast` interface from FishNet.
2. Use the appropriate broadcast struct when sending or receiving network messages for interactable objects.
3. Populate the required fields before sending the broadcast over the network.

### Example
```csharp
// Example 1: Sending a broadcast to use an interactable object
InteractableBroadcast broadcast = new InteractableBroadcast {
    InteractableID = 12345L
};
// Send broadcast over the network

// Example 2: Crafting an ability using an interactable object
AbilityCraftBroadcast craft = new AbilityCraftBroadcast {
    InteractableID = 12345L,
    TemplateID = 678,
    Events = new List<int> { 1, 2, 3 }
};
// Send craft broadcast over the network
```
---

## Best Practices

- Always populate all required fields before sending a broadcast.
- Use the correct broadcast struct for the specific interactable type to ensure proper handling on the receiving end.
- Keep broadcast structs minimal and only include necessary data for network efficiency.
