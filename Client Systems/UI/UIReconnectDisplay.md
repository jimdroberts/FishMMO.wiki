# UIReconnectDisplay Tutorial

## Introduction

`UIReconnectDisplay` is a UI control in FishMMO-Unity that provides feedback and controls to the player during network reconnect attempts. It displays the current attempt count, allows the user to cancel reconnecting, and integrates with the client/network systems for seamless MMO experience.

---

## 1. What is UIReconnectDisplay?

- Inherits from `UIControl` and provides a modal overlay during reconnect attempts.
- Shows the current reconnect attempt and total allowed attempts.
- Provides a Cancel button to abort reconnecting and return to the login screen.
- Listens to client events to show/hide itself automatically.

---

## 2. Key Features

- **Attempt Counter**: Displays the current and maximum reconnect attempts.
- **Cancel Button**: Allows the user to cancel reconnecting and return to login.
- **Event-Driven**: Subscribes to client reconnect and connection events for automatic UI updates.
- **Mouse Mode**: Enables mouse mode for user interaction during reconnect.
- **Automatic Hide**: Hides itself when reconnect succeeds, fails, or is cancelled.

---

## 3. Basic Usage

### Automatic Usage
- The reconnect display will show/hide automatically during reconnect attempts if properly hooked up in the UI and client systems.

### Manual Show/Hide
```csharp
uiReconnectDisplay.Show();  // Show reconnect UI
uiReconnectDisplay.Hide();  // Hide reconnect UI
```

### Cancel Reconnect
- The user can click the Cancel button to abort reconnecting and return to login.

---

## 4. Customization

- Assign custom button and label references in the inspector for your UI prefab.
- Extend or override event handlers for custom reconnect logic or UI feedback.
- Integrate with `UIManager` for modal stacking and Escape-to-close support.

---

## 5. Best Practices

- Integrate with your client/network manager for seamless reconnect feedback.
- Use clear, user-friendly messages for attempt counts and errors.
- Hide the reconnect UI as soon as reconnect succeeds or fails for a smooth transition.