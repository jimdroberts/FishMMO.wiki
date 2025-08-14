# InventoryController Tutorial

## Introduction

`InventoryController` is a component in FishMMO-Unity that manages a character's inventory slots, item activation, slot manipulation, and network synchronization. It provides a robust, event-driven system for MMO-style inventory management, supporting client-server updates and integration with other item systems.

---

## 1. What is InventoryController?

- Inherits from `ItemContainer` and implements `IInventoryController`.
- Manages a fixed number of inventory slots (default: 32) for storing items.
- Handles adding, removing, activating, and swapping items in the inventory.
- Integrates with the network to synchronize inventory state between server and client.

---

## 2. Key Features

- **Slot Management**: Supports adding, removing, and swapping items between slots.
- **Item Activation**: Allows items to be activated (used) if the character is alive.
- **Network Synchronization**: Listens for server broadcasts to update inventory state on the client.
- **Integration**: Supports swapping items with other inventories (e.g., bank, equipment).
- **State Reset**: Clears all items on character reset or respawn.

---

## 3. Basic Usage

### Adding InventoryController to a Character
- Attach `InventoryController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Manipulating Inventory Slots
```csharp
// Example: Activate an item in a slot
inventoryController.Activate(slotIndex);

// Example: Swap two slots
if (inventoryController.CanSwapItemSlots(from, to, InventoryType.Inventory))
{
    inventoryController.SwapItemSlots(from, to);
}
```

---

## 4. Client/Server Synchronization

- **Broadcasts**: On the client, registers for inventory update broadcasts from the server.
- **State Reset**: Clears all items on character reset or respawn.
- **Ownership**: Only the owning client receives and processes inventory updates.

---

## 5. Best Practices

- Use a fixed slot count for predictable inventory management.
- Always clear/reset inventory state on character respawn or state reset.
- Use events and broadcasts to keep UI and gameplay logic decoupled from the core inventory system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.
- Prevent swapping the same slot with itself to avoid unnecessary operations.