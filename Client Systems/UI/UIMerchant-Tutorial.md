# UIMerchant Tutorial

## Introduction

`UIMerchant` is a Unity UI component that manages the merchant/shop interface in the FishMMO-Unity client. It displays merchant tabs for items, abilities, and ability events, allows players to purchase from merchants, and integrates with the networked merchant system. This tutorial explains its features, usage, extension points, and best practices for customizing the merchant UI.

---

## Features

- Displays merchant tabs for items, abilities, and ability events
- Dynamically creates and manages entry buttons for each tab
- Integrates with the networked merchant system for real-time updates
- Handles purchases via Ctrl+click on entries
- Provides tabbed navigation and dynamic tab visibility
- Cleans up UI and unsubscribes from events on close or character change

## Usage

### Initialization
- Attach `UIMerchant` to your merchant/shop panel in the Unity UI.
- On client set (`OnClientSet`), registers for merchant broadcast events.
- On client unset (`OnClientUnset`), unregisters from merchant broadcast events.
- On destroying (`OnDestroying`), clears all entry slots.

---

### User Interaction
- **Tabs:** Switch between items, abilities, and ability events using tab buttons.
- **Entry Buttons:** Each entry (item, ability, or event) is represented by a `UITooltipButton` with click handlers.
- **Purchasing:** Ctrl+click an entry to purchase it from the merchant.
- **Dynamic Updates:** Merchant entries and tabs update in real time based on merchant data.

---

### Key Methods
- `OnClientSet()` / `OnClientUnset()`: Register/unregister for merchant broadcast events.
- `OnClientMerchantBroadcastReceived(...)`: Handles merchant data and sets up entry buttons and tabs.
- `SetButtonSlots(...)`: Creates entry buttons for a given tab and assigns click handlers.
- `Tab_OnClick(int)`: Switches between merchant tabs.
- `PurchaseEventEntry_OnCtrlClick(int, object[])`: Handles Ctrl+click purchases for the current tab.
- `ClearAllSlots()` / `ClearSlots(ref List<UITooltipButton>)`: Removes all entry buttons from the UI.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Entry Logic:** Extend `UITooltipButton` to support new interactions or visual effects.
- **Additional Tabs:** Add new merchant categories or features as needed.

---

## Best Practices

- Always unsubscribe from events and clear UI on close or character change.
- Keep merchant UI logic modular for easier maintenance and extension.
- Test with various merchant inventories and edge cases (empty tabs, many entries, etc.).