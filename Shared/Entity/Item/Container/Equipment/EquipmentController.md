## Description
Controls the character's equipment slots, handling equip/unequip logic and network synchronization. Manages client-server broadcasts for equipment changes and slot management.

---

## API Access

### Methods
- **public override void OnAwake()**

	*Initializes the equipment controller and adds slots for each equipment type.*

- **public override void ResetState(bool asServer)**

	*Resets the state of the equipment controller, clearing all equipped items and calling base reset logic.*
	*Parameters:*
		- bool asServer: True if called on the server.

- **public override void ReadPayload(NetworkConnection conn, Reader reader)**

	*Reads equipment data from the network payload and sets item slots accordingly.*
	*Parameters:*
		- NetworkConnection conn: The network connection.
		- Reader reader: The network reader.

- **public override void WritePayload(NetworkConnection conn, Writer writer)**

	*Writes equipment data to the network payload for synchronization.*
	*Parameters:*
		- NetworkConnection conn: The network connection.
		- Writer writer: The network writer.

- **public override void OnStartCharacter()**

	*Called when the character starts. Sets owners for equippable items and registers client broadcast handlers for equipment operations if the local player owns this equipment. Disables the controller for non-owners.*

- **public override void OnStopCharacter()**

	*Called when the character stops. Unregisters client broadcast handlers for equipment operations if the local player owns this equipment.*

- **private void OnClientEquipmentSetItemBroadcastReceived(EquipmentSetItemBroadcast msg, Channel channel)**

	*Handles a broadcast from the server to set a single equipment item. Equips the received item in the specified slot.*
	*Parameters:*
		- EquipmentSetItemBroadcast msg: The broadcast message containing item data.
		- Channel channel: The network channel used for the broadcast.

- **private void OnClientEquipmentSetMultipleItemsBroadcastReceived(EquipmentSetMultipleItemsBroadcast msg, Channel channel)**

	*Handles a broadcast from the server to set multiple equipment items. Equips each received item in the specified slot.*
	*Parameters:*
		- EquipmentSetMultipleItemsBroadcast msg: The broadcast message containing multiple items.
		- Channel channel: The network channel used for the broadcast.

- **private void OnClientEquipmentEquipItemBroadcastReceived(EquipmentEquipItemBroadcast msg, Channel channel)**

	*Handles a broadcast from the server to equip an item from another inventory. Performs the equip operation based on the source inventory type.*
	*Parameters:*
		- EquipmentEquipItemBroadcast msg: The broadcast message containing equip details.
		- Channel channel: The network channel used for the broadcast.

- **private void OnClientEquipmentUnequipItemBroadcastReceived(EquipmentUnequipItemBroadcast msg, Channel channel)**

	*Handles a broadcast from the server to unequip an item to another inventory. Performs the unequip operation based on the destination inventory type.*
	*Parameters:*
		- EquipmentUnequipItemBroadcast msg: The broadcast message containing unequip details.
		- Channel channel: The network channel used for the broadcast.

- **public override bool CanManipulate()**

	*Determines if the equipment can be manipulated (e.g., items moved or swapped). Always returns true unless base logic restricts manipulation.*
	*Returns:*
		- bool: True if manipulation is allowed, false otherwise.

- **public void Activate(int index)**

	*Activates the item in the specified equipment slot, typically triggering its use effect. Only activates if the character is alive and the item exists in the slot.*
	*Parameters:*
		- int index: The equipment slot index to activate.

- **public bool Equip(Item item, int inventoryIndex, IItemContainer container, ItemSlot toSlot)**

	*Equips the specified item into the given equipment slot, handling swaps and unequips as needed. Ensures slot compatibility and updates both equipment and source container.*
	*Parameters:*
		- Item item: The item to equip.
		- int inventoryIndex: The index in the source inventory.
		- IItemContainer container: The source item container (e.g., inventory or bank).
		- ItemSlot toSlot: The equipment slot to equip the item into.
	*Returns:*
		- bool: True if the item was successfully equipped, false otherwise.

- **public bool Unequip(IItemContainer container, byte slot, out List<Item> modifiedItems)**

	*Unequips the item from the specified slot and adds it to the given container (e.g., inventory or bank). Ensures the item can be added before removing it from the equipment slot.*
	*Parameters:*
		- IItemContainer container: The destination item container.
		- byte slot: The equipment slot to unequip from.
		- out List<Item> modifiedItems: The list of items modified during the operation.
	*Returns:*
		- bool: True if the item was successfully unequipped and added, false otherwise.

---

## Basic Usage

### Setup
1. Ensure the character has an EquipmentController attached and initialized.
2. Register the necessary network broadcasts for equipment operations.
3. Configure equipment slots and item templates as needed in the Inspector or via script.
4. Initialize the controller during character startup.

### Example
```csharp
// Example 1: Equipping an item to a character's equipment slot
// Assume 'equipmentController' is a valid EquipmentController instance and 'item' is an equippable Item.
ItemSlot slot = ItemSlot.Helmet;
bool equipped = equipmentController.Equip(item, inventoryIndex, inventoryController, slot);
// Checks if the item was equipped successfully.
if (equipped) {
    Debug.Log("Item equipped!");
}

// Example 2: Unequipping an item from a slot to inventory
// Assume 'equipmentController' and 'inventoryController' are valid instances.
List<Item> modifiedItems;
bool unequipped = equipmentController.Unequip(inventoryController, (byte)ItemSlot.Helmet, out modifiedItems);
if (unequipped) {
    Debug.Log("Item unequipped!");
}
```
---

## Best Practices

- Always check CanManipulate() before performing equipment operations.
- Register and unregister network broadcasts appropriately to avoid memory leaks or unexpected behavior.
- Ensure slot compatibility when equipping items to prevent logic errors.
- Use clear and descriptive logging for equipment actions to aid debugging.
- Handle null checks for items and containers to prevent runtime exceptions.
