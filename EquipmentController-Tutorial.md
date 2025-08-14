# EquipmentController Tutorial

## Introduction

`EquipmentController` is a component in FishMMO-Unity that manages a character's equipment slots, handling equip/unequip logic, slot management, and network synchronization. It provides a robust, event-driven system for MMO-style equipment management, supporting client-server updates and integration with other item systems.

---

## 1. What is EquipmentController?

- Inherits from `ItemContainer` and implements `IEquipmentController`.
- Manages equipment slots for all equippable item types (one slot per `ItemSlot` enum value).
- Handles equipping, unequipping, activating, and swapping equipment items.
- Integrates with the network to synchronize equipment state between server and client.

---

## 2. Key Features

- **Slot Management**: Supports equipping, unequipping, and swapping items between equipment slots and other containers (inventory, bank).
- **Equip/Unequip Logic**: Ensures slot compatibility, handles attribute changes, and manages item ownership.
- **Item Activation**: Allows equipped items to be activated (used) if the character is alive.
- **Network Synchronization**: Listens for server broadcasts to update equipment state on the client.
- **Integration**: Supports equipping/unequipping items to/from inventory and bank.
- **State Reset**: Clears all equipment on character reset or respawn.

---

## 3. Basic Usage

### Adding EquipmentController to a Character
- Attach `EquipmentController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Equipping and Unequipping Items
```csharp
// Example: Equip an item from inventory
equipmentController.Equip(item, inventoryIndex, inventoryController, ItemSlot.Weapon);

// Example: Unequip an item to inventory
equipmentController.Unequip(inventoryController, (byte)ItemSlot.Weapon, out var modifiedItems);
```

### Activating Equipment
```csharp
// Example: Activate an equipped item
equipmentController.Activate(slotIndex);
```

---

## 4. Client/Server Synchronization

- **Broadcasts**: On the client, registers for equipment update broadcasts from the server.
- **State Reset**: Clears all equipment on character reset or respawn.
- **Ownership**: Only the owning client receives and processes equipment updates.

---

## 5. Best Practices

- Use the `ItemSlot` enum to define all possible equipment slots.
- Always clear/reset equipment state on character respawn or state reset.
- Use events and broadcasts to keep UI and gameplay logic decoupled from the core equipment system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.
- Ensure slot compatibility when equipping items to prevent errors.