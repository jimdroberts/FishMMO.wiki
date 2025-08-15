## Description
UI control for displaying and managing the player's inventory UI. It instantiates inventory slot buttons, populates each slot from the character's `IInventoryController`, and listens for slot update events to refresh the UI.

---

## API Access

### Fields
- **public RectTransform content**

	*Parent RectTransform that holds the inventory slot button instances.*

- **public UIInventoryButton buttonPrefab**

	*Prefab used to instantiate individual inventory slot buttons.*

- **public List<UIInventoryButton> inventorySlots**

	*List of currently instantiated inventory slot buttons for the UI.*

### Methods
- **public override void OnDestroying()**

	*Called when the UI is being destroyed. Cleans up and destroys instantiated slot buttons.*

- **private void DestroySlots()**

	*Destroys all existing slot button GameObjects and clears the `inventorySlots` list.*

- **public override void OnPreSetCharacter()**

	*Unsubscribes from `IInventoryController.OnSlotUpdated` if the previous character had an inventory controller.*

- **public override void OnPostSetCharacter()**

	*Initializes inventory slot buttons based on the `IInventoryController.Items` collection, assigns references (Character, ReferenceID, Type), sets icons and amount text for existing items, and subscribes to slot update events.*

- **public void OnInventorySlotUpdated(IItemContainer container, Item item, int inventoryIndex)**

	*Event handler invoked when an inventory slot changes. Updates the corresponding `UIInventoryButton` display or clears it when the slot is empty.*

---

## Basic Usage

### Setup
1. Attach `UIInventory` to a UI GameObject under a Canvas.
2. Set `content` to a RectTransform container (use layout groups for automatic layout).
3. Assign `buttonPrefab` to a `UIInventoryButton` prefab that contains an icon and amount text.
4. Ensure the player's `IPlayerCharacter` and its `IInventoryController` are available when the UI is initialized.

### Example
```csharp
var uiInventory = GetComponent<UIInventory>();
uiInventory.buttonPrefab = inventoryButtonPrefab;
uiInventory.content = inventoryContentTransform;

// OnPostSetCharacter will create slot buttons and populate them automatically from the inventory controller.
```

---

## Best Practices

- Use layout components for `content` (GridLayoutGroup/ContentSizeFitter) to keep inventory slots aligned.
- Keep `OnInventorySlotUpdated` lightweight; avoid heavy allocations in the update callback.
- Consider pooling `UIInventoryButton` instances if the inventory is recreated frequently to reduce GC churn.
- Validate `Item.Template` before accessing its `Icon` to avoid null reference exceptions.
- Clear event subscriptions in `OnPreSetCharacter` to prevent duplicate handlers when switching characters.
