# UIMenu Tutorial

## Introduction

`UIMenu` is a simple Unity UI component in FishMMO-Unity that manages the main menu interface, providing options for accessing settings, quitting to the login screen, or exiting the game. It acts as a central hub for essential game actions and is typically accessed via an in-game menu button or hotkey. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing the main menu UI in your project.

---

## Features

- Provides buttons for Options, Quit to Login, and Quit
- Integrates with the UIManager to show the options menu
- Calls client methods to handle quitting to login or exiting the game
- Simple, modular design for easy extension

## Usage

### Initialization
- Attach `UIMenu` to your main menu UI panel in the Unity Canvas.
- Connect the Options, Quit to Login, and Quit buttons to the corresponding methods: `OnButtonOptions`, `OnButtonQuitToLogin`, and `OnButtonQuit`.

---

### Button Actions
- **Options:** Calls `UIManager.TryGet("UIOptions", out UIOptions)` and shows the options UI if available.
- **Quit to Login:** Calls `Client.QuitToLogin()` to return the player to the login screen.
- **Quit:** Calls `Client.Quit()` to exit the game client.

---

### Key Methods
- `OnButtonOptions()`: Shows the options UI.
- `OnButtonQuitToLogin()`: Returns to the login screen.
- `OnButtonQuit()`: Exits the game.

---

## Customization & Extension

- **Add More Buttons:** Extend the menu with additional actions (e.g., Help, Credits, Logout).
- **UI Styling:** Customize the layout, button styles, and transitions to match your game's theme.
- **Confirmation Dialogs:** Add confirmation prompts for quitting or logging out to prevent accidental exits.

---

## Best Practices

- Ensure all menu actions are accessible and clearly labeled for the player.
- Test menu actions in all game states (in-game, loading, disconnected, etc.).
- Use confirmation dialogs for critical actions like quitting or logging out.