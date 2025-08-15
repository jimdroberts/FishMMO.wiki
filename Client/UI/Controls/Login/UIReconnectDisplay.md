## Description
A UI control for managing the reconnect display in the FishMMO client. Handles user interaction and feedback during automatic reconnect attempts, including showing attempt counts and allowing the user to cancel reconnecting. Integrates with the client event system to update UI state and respond to connection events.

---

## API Access

### Fields
- **public Button CancelButton**

	*The button to cancel the reconnect attempt.*

- **public TMP_Text CancelButtonText**

	*The text label for the cancel button.*

- **public TMP_Text AttemptCounterText**

	*The text label displaying the current reconnect attempt count.*

### Methods
- **public override void OnClientSet()**

	*Called when the client is set. Subscribes to reconnect and connection events.*

- **public override void OnClientUnset()**

	*Called when the client is unset. Unsubscribes from reconnect and connection events.*

- **public void OnReconnectAttemptsChanged(byte attempts, byte maxAttempts)**

	*Event handler for when the reconnect attempt count changes. Updates UI and shows/hides controls. If attempts exceed max, returns to login screen.*

- **public void OnCancelClicked()**

	*Event handler for when the cancel button is clicked. Cancels reconnect and hides the UI.*

- **public void OnCloseScreen()**

	*Event handler for when the reconnect screen should be closed. Hides the UI.*

---

## Basic Usage

### Setup
1. Attach `UIReconnectDisplay` to a reconnect UI GameObject in the Unity Editor.
2. Assign the `CancelButton`, `CancelButtonText`, and `AttemptCounterText` fields in the Inspector.
3. Ensure the client event system is properly configured to trigger reconnect events.

### Example
```csharp
// Example usage in a MonoBehaviour
public UIReconnectDisplay reconnectDisplay;

void Start() {
    reconnectDisplay.OnClientSet();
}

// When reconnect is needed
reconnectDisplay.OnReconnectAttemptsChanged(2, 5);

// To cancel reconnect
reconnectDisplay.OnCancelClicked();
```

---

## Best Practices

- Always assign all UI references in the Inspector to avoid null reference errors.
- Use event subscriptions in `OnClientSet`/`OnClientUnset` to avoid memory leaks.
- Only show the reconnect UI when necessary to avoid confusing the user.
- Ensure `InputManager.MouseMode` is set appropriately for user interaction during reconnect.
