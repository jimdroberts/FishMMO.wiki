# HotkeySystem Tutorial

## Introduction

`HotkeySystem` is a server-side component in FishMMO-Unity responsible for managing player hotkeys, including setting and updating hotkey assignments for abilities, items, or actions. It processes hotkey broadcasts from clients, validates input, and updates the player's hotkey data accordingly. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing hotkey management in your MMO server.

---

## Features

- Registers and handles hotkey set and hotkey set multiple broadcasts from clients
- Validates and updates hotkey assignments for player characters
- Supports batch updates for multiple hotkeys
- Ensures hotkey data is always consistent and up to date
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `HotkeySystem` is typically attached to the world/scene server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers handlers for hotkey set and hotkey set multiple broadcasts from clients.
- On destruction (`Destroying()`), it unregisters the handlers to prevent memory leaks.

---

### Hotkey Management Flow
- **Set Hotkey:** Handles single hotkey set requests, validates the hotkey list and slot, and updates the player's hotkey data.
- **Set Multiple Hotkeys:** Handles batch hotkey set requests, iterates through each entry, validates, and updates the player's hotkey data.

---

### Key Methods
- `InitializeOnce()`: Registers hotkey set and hotkey set multiple broadcast handlers.
- `Destroying()`: Unregisters handlers for cleanup.
- `OnServerHotkeySetBroadcastReceived()`: Handles single hotkey set requests.
- `OnServerHotkeySetMultipleBroadcastReceived()`: Handles batch hotkey set requests.

---

## Customization & Extension

- **Hotkey Limits:** Adjust the maximum number of hotkeys via configuration.
- **Validation:** Add custom validation for hotkey assignments (e.g., restrictions, cooldowns).
- **Events/Logging:** Add events or logs for hotkey changes and actions.

---

## Best Practices

- Always validate hotkey lists and slots before updating data.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Test hotkey management with various edge cases (invalid slots, rapid changes, etc.).