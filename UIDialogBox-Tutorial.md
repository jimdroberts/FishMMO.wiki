# UIDialogBox Tutorial

## Introduction

`UIDialogBox` is a reusable dialog UI control in FishMMO-Unity for displaying prompts, confirmations, and alerts to the user. It supports Accept and Cancel/Close actions, customizable button labels, and integrates with the UIControl and UIManager systems for consistent MMO UI behavior.

---

## 1. What is UIDialogBox?

- Inherits from `UIControl` and provides a modal dialog with a prompt and action buttons.
- Displays a label for the prompt and buttons for Accept and Cancel/Close.
- Supports Accept and Cancel callbacks for flexible integration.
- Dynamically updates button visibility and labels based on provided callbacks.

---

## 2. Key Features

- **Prompt Label**: Shows a custom message or question to the user.
- **Accept/Cancel Buttons**: Shows Accept and Cancel (or Close) buttons as needed.
- **Customizable Labels**: Automatically sets the Cancel button label to "Cancel" or "Close" as appropriate.
- **Accept/Cancel Callbacks**: Invokes provided actions on Accept or Cancel.
- **Reusable**: Can be opened with different prompts and callbacks as needed.
- **Cleanup**: Clears callbacks and input state on close to prevent leaks.

---

## 3. Basic Usage

### Opening the Dialog
```csharp
uiDialogBox.Open(
    "Are you sure you want to delete this item?",
    () => Debug.Log("User accepted!"),
    () => Debug.Log("User cancelled.")
);
```

### Accepting or Cancelling
- The user clicks Accept to invoke the callback, or Cancel/Close to invoke the cancel callback.
- Button visibility and labels are set automatically based on which callbacks are provided.

---

## 4. Customization

- Set the prompt label and button references in the inspector for your UI prefab.
- Extend or override methods for custom validation or UI feedback.
- Integrate with `UIManager` for modal stacking and Escape-to-close support.

---

## 5. Best Practices

- Always clear callbacks and input state on close to avoid memory leaks.
- Use for confirmations, alerts, and any modal dialog needs.
- Use with other UI controls for multi-step dialogs or wizards.