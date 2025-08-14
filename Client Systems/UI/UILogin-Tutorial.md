# UILogin Tutorial

## Introduction

`UILogin` is a Unity UI component that manages the login and registration process for the FishMMO-Unity client. It provides fields for username and password input, handles user authentication, account creation, and displays status or error messages. This tutorial explains its features, usage, extension points, and best practices for customizing the login workflow.

---

## Features

- Username and password input fields
- Buttons for login, registration, and options
- Status and handshake message display
- Handles authentication, account creation, and error feedback
- Integrates with other UI panels (e.g., options, dialog boxes)
- Supports reconnect and quit actions

## Usage

### Initialization
- Attach `UILogin` to your login panel in the Unity UI.
- On client set (`OnClientSet`), subscribes to connection and authentication events.
- On client unset (`OnClientUnset`), unsubscribes from all events to prevent memory leaks.

---

### User Interaction
- **Login:** User enters credentials and clicks the login button. Input is validated before attempting to connect.
- **Register:** User enters credentials and clicks the register button to create a new account.
- **Options:** Opens the options panel for additional settings.
- **Status Feedback:** Displays connection status, errors, and authentication results.
- **Quit:** Allows the user to quit the application.

---

### Key Methods
- `OnClientSet()` / `OnClientUnset()`: Manage event subscriptions.
- `OnClick_Login()`: Validates input and initiates login.
- `OnClick_OnRegister()`: Initiates account creation.
- `OnClick_OnOptions()`: Opens the options panel.
- `OnClick_Quit()`: Quits the application.
- `Authenticator_OnClientAuthenticationResult(...)`: Handles authentication results and feedback.
- `OnLoginAuthenticationDialog(string)`: Shows error dialogs and disconnects on failure.
- `OnLoginSuccess()`: Handles successful login and requests the character list.
- `SetSignInLocked(bool)`: Enables/disables controls to prevent duplicate actions.

---

## Customization & Extension

- **UI Styling:** Customize the layout, input fields, and buttons to match your game's theme.
- **Validation:** Extend input validation for usernames and passwords as needed.
- **Additional Fields:** Add new UI elements (e.g., remember me, two-factor authentication) and update logic accordingly.
- **Feedback:** Enhance status messages or add animations for better user experience.
- **Options Panel:** Integrate more settings or preferences in the options panel.

---

## Best Practices

- Always unsubscribe from events in `OnClientUnset` to avoid memory leaks.
- Use clear and informative feedback for all authentication results.
- Lock controls during network operations to prevent duplicate requests.
- Test login and registration with various edge cases (invalid input, server errors, etc.).
- Keep network and UI logic modular for easier maintenance and extension.