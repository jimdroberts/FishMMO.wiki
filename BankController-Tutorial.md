# BankController Tutorial

## Introduction

`BankController` is a component in FishMMO-Unity that manages a character's bank inventory, including currency and item slots. It provides a robust, event-driven system for MMO-style bank management, supporting client-server updates and integration with other item systems.

---

## 1. What is BankController?

- Inherits from `ItemContainer` and implements `IBankController`.
- Manages a large number of bank slots (default: 100) for storing items and currency.
- Handles adding, removing, and swapping items in the bank.
- Integrates with the network to synchronize bank state between server and client.

---

## 2. Key Features

- **Slot Management**: Supports adding, removing, and swapping items between bank slots and with inventory.
- **Currency Management**: Tracks the amount of currency stored in the bank.
- **Network Synchronization**: Listens for server broadcasts to update bank state on the client.
- **Integration**: Supports swapping items with other inventories (e.g., inventory, equipment).
- **State Reset**: Clears all items and currency on character reset or respawn.

---

## 3. Basic Usage

### Adding BankController to a Character
- Attach `BankController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Manipulating Bank Slots
```csharp
// Example: Swap two slots in the bank
if (bankController.CanSwapItemSlots(from, to, InventoryType.Bank))
{
    bankController.SwapItemSlots(from, to);
}

// Example: Move an item from inventory to bank (handled via broadcasts)
// See InventoryController and BankController for integration logic.
```

---

## 4. Client/Server Synchronization

- **Broadcasts**: On the client, registers for bank update broadcasts from the server.
- **State Reset**: Clears all items and currency on character reset or respawn.
- **Ownership**: Only the owning client receives and processes bank updates.

---

## 5. Best Practices

- Use a fixed slot count for predictable bank management.
- Always clear/reset bank state on character respawn or state reset.
- Use events and broadcasts to keep UI and gameplay logic decoupled from the core bank system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.
- Prevent swapping the same slot with itself to avoid unnecessary operations.