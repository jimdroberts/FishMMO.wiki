# UIServerSelect Tutorial

## Introduction

`UIServerSelect` is a Unity UI component that manages the server selection screen in the FishMMO-Unity client. It displays a list of available servers, allows players to select and connect to a server, refresh the server list, and handles all related UI and network interactions. This tutorial explains its features, usage, extension points, and best practices for customizing the server selection workflow.

---

## Features

- Displays a dynamic list of available servers using UI buttons
- Allows selection and connection to a server
- Refreshes the server list with a configurable cooldown
- Handles network broadcasts for server list updates
- Provides UI feedback and confirmation dialogs for errors
- Integrates with other UI panels (e.g., login, dialog boxes)

## Usage

### Initialization
- Attach `UIServerSelect` to your server selection panel in the Unity UI.
- On client set (`OnClientSet`), registers for server list and authentication events.
- On client unset (`OnClientUnset`), unregisters from all events to prevent memory leaks.

---

### User Interaction
- **Server List:** Populated dynamically from server broadcasts. Each server is represented by a `ServerDetailsButton`.
- **Selection:** Clicking a server button highlights it and enables the connect action.
- **Connect:** The connect button initiates a connection to the selected server.
- **Refresh:** The refresh button requests an updated server list, limited by a cooldown timer.
- **Quit:** Options to return to login or quit the application.

---

### Key Methods
- `OnClientSet()` / `OnClientUnset()`: Manage event subscriptions.
- `OnClientServerListBroadcastReceived(...)`: Populates the server list UI from server data.
- `OnServerSelected(ServerDetailsButton)`: Handles UI updates for selected server.
- `OnClick_ConnectToServer()`: Connects to the selected server.
- `OnClick_Refresh()`: Requests an updated server list.
- `OnClick_QuitToLogin()` / `OnClick_Quit()`: Handles quitting actions.
- `SetConnectToServerLocked(bool)`: Enable/disable connect button to prevent duplicate actions.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and transitions to match your game's theme.
- **Server Details:** Extend `ServerDetailsButton` to show more info (e.g., population, ping, status).
- **Refresh Logic:** Adjust the refresh rate or add auto-refresh features.
- **Additional Actions:** Add new buttons or actions (e.g., favorite servers, filters) by extending the UI and logic.

---

## Best Practices

- Always unregister from events in `OnClientUnset` to avoid memory leaks.
- Use confirmation dialogs for error feedback.
- Keep UI feedback clear and responsive for a smooth user experience.
- Test with various server list sizes and edge cases (no servers, full servers, etc.).
- Keep network and UI logic modular for easier maintenance and extension.