# CharacterInventorySystem Tutorial

## Introduction

`CharacterInventorySystem` is a server-side component in FishMMO-Unity responsible for managing player inventory, equipment, and bank actions. It handles item removal, swapping, equipping, and unequipping, and ensures all changes are synchronized with the database and client. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing inventory logic in your MMO server.

---

## Features

- Registers and handles inventory, equipment, and bank actions from clients
- Supports item removal, slot swapping, equipping, and unequipping
- Synchronizes all changes with the database
- Broadcasts updates to clients for real-time UI feedback
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `CharacterInventorySystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers handlers for inventory, equipment, and bank broadcasts from clients.
- On destruction (`Destroying()`), it unregisters the handlers to prevent memory leaks.

---

### Inventory Management Flow
- **Remove Item:** Handles item removal requests, updates the database, and notifies the client.
- **Swap Slots:** Handles slot swap requests within or between containers, updates the database, and notifies the client.
- **Equip/Unequip:** Handles equipment actions, updates the database, and notifies the client.
- **Bank Actions:** Handles bank item removal and slot swapping similarly.

---

### Key Methods
- `InitializeOnce()`: Registers all relevant broadcast handlers.
- `Destroying()`: Unregisters handlers for cleanup.
- `SwapContainerItems()`: Swaps items within or between containers and updates the database.
- `OnServerInventoryRemoveItemBroadcastReceived()`: Handles item removal requests.
- `OnServerInventorySwapItemSlotsBroadcastReceived()`: Handles slot swap requests.
- (Similar methods for equipment and bank actions.)

---

## Customization & Extension

- **Container Types:** Extend to support new container types (e.g., quest items, crafting bags).
- **Validation:** Add custom validation for item actions (e.g., restrictions, cooldowns).
- **Events/Logging:** Add events or logs for inventory changes and actions.

---

## Best Practices

- Always synchronize inventory changes with the database and client to prevent desync.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test inventory actions with various edge cases (full inventory, invalid swaps, etc.).