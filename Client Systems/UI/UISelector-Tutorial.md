# UISelector Tutorial

## Introduction

`UISelector` is a reusable UI control in FishMMO-Unity that presents a list of selectable options to the user. It dynamically creates buttons for each option, manages selection state, and provides callbacks for accept/cancel actions. This makes it ideal for item pickers, event selectors, or any scenario where the player must choose from a list.

---

## 1. What is UISelector?

- Inherits from `UIControl` and provides a modal selection interface.
- Dynamically generates a list of buttons for selectable objects.
- Handles user input for selection, confirmation, and cancellation.
- Cleans up UI elements and state when closed.

---

## 2. Key Features

- **Dynamic Button Generation**: Instantiates a button for each selectable object using a prefab.
- **Selection State**: Tracks the currently selected index and highlights the chosen option.
- **Accept/Cancel Callbacks**: Invokes a callback with the selected object's ID on accept, or cancels cleanly.
- **Reusable**: Can be opened with any list of objects implementing `ICachedObject`/`ITooltip`.
- **Cleanup**: Destroys all generated buttons and resets state on close.

---

## 3. Basic Usage

### Opening the Selector
```csharp
// Open the selector with a list of objects and a callback for when the user accepts
uiSelector.Open(myObjectList, selectedId => {
    Debug.Log($"User selected object with ID: {selectedId}");
});
```

### Accepting or Cancelling
- The user selects an option and clicks Accept to invoke the callback.
- Clicking Cancel or closing the window will clear the selection and UI.

---

## 4. Customization

- Assign a custom button prefab (`UITooltipButton`) and parent transform for layout.
- Extend or override methods for custom selection logic or UI feedback.
- Use with any object implementing `ICachedObject` and `ITooltip` for flexible data sources.

---

## 5. Best Practices

- Always call `Open()` with a fresh list and callback for each use.
- Use the provided cleanup logic to avoid memory leaks or stale UI.
- Customize button appearance and tooltips for a better user experience.
- Integrate with `UIManager` for modal stacking and Escape-to-close support.