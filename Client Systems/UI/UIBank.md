# UIBank

## Description
Client-side UI for the player's bank/storage interface. Responsibilities include displaying stored items, handling deposits/withdrawals, organizing tabs/folders, showing item details and totals, handling currency display and transfers, and sending storage requests to the server. It should remain a non-authoritative view — the server remains the source of truth for inventory state.

---

## API Access

### Fields
- **[SerializeField] private RectTransform bankWindowRoot**

	[small]Root container for the bank UI window/panel.[/small]

- **[SerializeField] private GameObject itemSlotPrefab**

	Prefab for individual item slots (icon, count, tooltip, selection highlight).

- **[SerializeField] private Transform slotsParent**

	Parent transform under which item slot instances are created/pooled.

- **[SerializeField] private Button depositAllButton / withdrawAllButton**

	Buttons for quick deposit/withdraw actions.

- **[SerializeField] private TextMeshProUGUI currencyText**

	Displays player's banked currency and free space information.

- **private IBankProvider _provider**

	Data provider interface that exposes bank contents, capacity, and performs server RPCs for transfers.

- **private ObjectPool<GameObject> _slotPool**

	Pool for reusing item slot GameObjects.

### Properties
- **public bool IsOpen { get; private set; }**
	Whether the bank UI is currently open and interactive.
- **public int SelectedTab { get; private set; }**
	Active tab index for categorized storage (materials, gear, consumables, etc.).
- **public int Capacity { get; private set; }**
	Total capacity of the bank (from provider/server).
- **public int UsedSlots { get; private set; }**
	Number of currently used slots.

### Methods
- **private void Awake()**
	Initializes ui references, validation, and optionally prewarms the slot pool.
- **private void OnEnable() / private void OnDisable()**
	Subscribes/unsubscribes to provider events (bank updates, slot changes, capacity changes).
- **public void BindProvider(IBankProvider provider)**
	Binds the UI to the user's bank provider and registers callbacks.
- **public void Open(int tabIndex = 0)**
	Displays the bank UI and populates slots for the selected tab.
- **public void Close()**
	Hides the bank UI and clears transient selection/state.
- **public void Refresh()**
	Reloads the visible slots from provider data, using pooling to minimize instantiation.
- **public void OnDepositItem(ItemData item, int count)**
	Sends a deposit request to the provider for the given item and count.
- **public void OnWithdrawItem(ItemData item, int count)**
	Sends a withdrawal request to the provider for the given item and count.
- **public void OnMoveItem(int fromSlot, int toSlot)**
	Requests a server-side move/reorder within the bank (if supported) and updates UI optimistically or on response.
- **public void ClaimAll()**
	Claims available bank rewards or returns items from a temporary hold (project-specific feature).
- **private void UpdateCurrencyDisplay()**
	Updates the displayed currency and capacity values.

---

## Basic Usage

### Setup
1. Add `UIBank` to a persistent UI manager or a dedicated banking UI GameObject in your scene.
2. Assign `bankWindowRoot`, `itemSlotPrefab`, `slotsParent`, `depositAllButton`, and other UI refs in the inspector.
3. Implement or provide an `IBankProvider` that communicates with the server to fetch bank contents and perform item transfers.
4. Call `BindProvider(provider)` for the local player and `Open()` when the player interacts with a banking NPC or terminal.
5. Ensure server responses update the provider and the UI reacts to provider events (Refresh/Update).

### Example
```csharp
uiBank.BindProvider(player.BankProvider);
uiBank.Open();

// Deposit a stack from inventory
uiBank.OnDepositItem(selectedItem, selectedCount);

// Withdraw single item from a slot
uiBank.OnWithdrawItem(slot.Item, 1);
```

---

## Best Practices

- Keep authoritative logic on the server; the client should only send requests and render received state.
- Use pooling for item slots and prewarm for large banks to avoid spikes when opening the UI.
- Debounce rapid user actions (mass deposit/withdraw) and present progress or cooldown to avoid flooding the server.
- Provide clear feedback for failed transfer requests and reconcile UI when the server reports different state.
- Support batch operations (deposit all, withdraw all) but confirm with the player for destructive actions.
- Localize item names, descriptions, and UI text. Avoid concatenating localized strings at runtime.
- Consider optimistic UI updates for responsiveness but always revert on server rejection with user-visible messages.

---

Notes:
- This documentation assumes existence of lightweight types such as `ItemData`, `IBankProvider`, and a pooling utility. Adjust method names and parameter types to match the actual `UIBank.cs` implementation.
