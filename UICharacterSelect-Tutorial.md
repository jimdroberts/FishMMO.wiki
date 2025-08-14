# UICharacterSelect Tutorial

## Introduction

`UICharacterSelect` is a Unity UI component that manages the character selection screen in the FishMMO-Unity client. It displays a list of available characters, allows players to select, connect, create, or delete characters, and handles all related UI and network interactions. This tutorial explains its features, usage, extension points, and best practices for customizing the character selection workflow.

---

## Features

- Displays a dynamic list of player characters using UI buttons
- Allows selection, connection, and deletion of characters
- Integrates with character creation and login panels
- Handles network broadcasts for character list, creation, and deletion
- Provides UI feedback and confirmation dialogs for destructive actions
- Supports cinematic camera transitions during character selection

---

## Usage

### Initialization
- Attach `UICharacterSelect` to your character selection panel in the Unity UI.
- On client set (`OnClientSet`), subscribes to network and authentication events, and registers for character-related broadcasts.
- On client unset (`OnClientUnset`), unsubscribes from all events to prevent memory leaks.

---

### User Interaction
- **Character List:** Populated dynamically from server broadcasts. Each character is represented by a `CharacterDetailsButton`.
- **Selection:** Clicking a character button highlights it and enables connect/delete actions.
- **Connect:** The connect button sends a selection broadcast to the server and transitions to the game world.
- **Delete:** The delete button prompts for confirmation before sending a deletion request.
- **Create:** The create button opens the character creation panel.
- **Quit:** Options to return to login or quit the application.

---

### Key Methods
- `OnClientSet()` / `OnClientUnset()`: Manage event subscriptions.
- `OnClientCharacterListBroadcastReceived(...)`: Populates the character list UI from server data.
- `OnClientCharacterCreateBroadcastReceived(...)`: Adds a new character to the list after creation.
- `OnClientCharacterDeleteBroadcastReceived(...)`: Removes a character from the list after deletion.
- `OnCharacterSelected(CharacterDetailsButton)`: Handles UI updates for selected character.
- `OnClick_SelectCharacter()`: Connects with the selected character.
- `OnClick_DeleteCharacter()`: Prompts and deletes the selected character.
- `OnClick_CreateCharacter()`: Opens the character creation panel.
- `OnClick_QuitToLogin()` / `OnClick_Quit()`: Handles quitting actions.
- `SetConnectButtonLocked(bool)` / `SetDeleteButtonLocked(bool)`: Enable/disable buttons to prevent duplicate actions.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and transitions to match your game's theme.
- **Character Details:** Extend `CharacterDetailsButton` to show more info (e.g., stats, preview models).
- **Camera Effects:** Use the `CinematicCamera` for animated transitions or add new effects.
- **Additional Actions:** Add new buttons or actions (e.g., rename, inspect) by extending the UI and logic.
- **Event Hooks:** Use `OnCharacterListStart` and `OnCharacterListEnd` to trigger custom logic during list updates.

---

## Best Practices

- Always unsubscribe from events in `OnClientUnset` to avoid memory leaks.
- Use confirmation dialogs for destructive actions like deletion.
- Keep UI feedback clear and responsive for a smooth user experience.
- Test with various character list sizes and edge cases (no characters, max characters, etc.).
- Keep network and UI logic modular for easier maintenance and extension.