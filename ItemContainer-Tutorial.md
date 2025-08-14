# ItemContainer Tutorial

## Introduction

`ItemContainer` is an abstract base class in FishMMO-Unity for managing collections of items, such as inventories, equipment, and banks. It provides a flexible, extensible system for slot and item management, supporting stacking, swapping, and event-driven updates for MMO-scale item systems.

---

## 1. What is ItemContainer?

- Inherits from `CharacterBehaviour` and implements `IItemContainer`.
- Provides core logic for managing a list of item slots and the items they contain.
- Used as the base class for `InventoryController`, `EquipmentController`, `BankController`, and other item containers.
- Handles slot validation, item addition/removal, stacking, swapping, and slot update events.

---

## 2. Key Features

- **Slot Management**: Supports adding, removing, and swapping items between slots.
- **Stacking**: Handles stackable items, including adding to existing stacks and splitting stacks.
- **Slot Validation**: Ensures slot indices are valid and checks for empty slots.
- **Event-Driven**: Exposes an event for slot updates, making it easy to connect to UI and other systems.
- **Integration**: Designed to be extended by specialized containers (inventory, equipment, bank, etc.).

---

## 3. Basic Usage

### Extending ItemContainer
- Create a new class that inherits from `ItemContainer` (e.g., `InventoryController`).
- Implement or override methods as needed for your specific container type.

### Manipulating Items and Slots
```csharp
// Example: Add slots to the container
itemContainer.AddSlots(null, 32);

// Example: Add an item (with stacking logic)
itemContainer.TryAddItem(item, out var modifiedItems);

// Example: Swap two slots
itemContainer.SwapItemSlots(from, to);

// Example: Remove an item from a slot
itemContainer.RemoveItem(slotIndex);
```

---

## 4. Slot and Item Queries

- **IsValidSlot(slot)**: Checks if a slot index is valid.
- **IsSlotEmpty(slot)**: Checks if a slot is empty.
- **TryGetItem(slot, out item)**: Gets the item in a slot, if any.
- **ContainsItem(template)**: Checks if the container has an item of a given template.
- **GetItemCount(template)**: Counts all items (and stacks) of a given template.
- **HasFreeSlot() / FreeSlots() / FilledSlots()**: Slot availability queries.

---

## 5. Best Practices

- Use `ItemContainer` as the base for all item storage systems to ensure consistency and code reuse.
- Always validate slot indices before accessing or modifying slots.
- Use the provided events to keep UI and gameplay logic decoupled from the core item system.
- Override and extend methods in derived classes for specialized behavior (e.g., equipment restrictions, bank size).