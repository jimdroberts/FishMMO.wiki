# UIDialogInputBox Tutorial

## Introduction

`UIDialogInputBox` is a reusable dialog UI control in FishMMO-Unity that prompts the user for text input, with Accept and Cancel actions. It is ideal for name entry, chat, confirmation dialogs, or any scenario where you need to collect a string from the player.

---

## 1. What is UIDialogInputBox?

- Inherits from `UIControl` and provides a modal dialog with a prompt and input field.
- Displays a label for the prompt and a TMP input field for user text entry.
- Supports Accept and Cancel callbacks for flexible integration.
- Cleans up callbacks and input state when closed.

---

## 2. Key Features

- **Prompt Label**: Shows a custom message or question to the user.
- **TMP Input Field**: Collects user text input, with validation for non-empty input.
- **Accept/Cancel Callbacks**: Invokes provided actions on Accept or Cancel.
- **Reusable**: Can be opened with different prompts and callbacks as needed.
- **Cleanup**: Clears callbacks and input state on close to prevent leaks.

---

## 3. Basic Usage

### Opening the Dialog
```csharp
uiDialogInputBox.Open(
    "Enter your character name:",
    name => Debug.Log($"User entered: {name}"),
    () => Debug.Log("User cancelled.")
);
```

### Accepting or Cancelling
- The user enters text and clicks Accept to invoke the callback with the input string.
- Clicking Cancel or closing the dialog will invoke the cancel callback (if provided).

---

## 4. Customization

- Set the prompt label and input field in the inspector for your UI prefab.
- Extend or override methods for custom validation or UI feedback.
- Integrate with `UIManager` for modal stacking and Escape-to-close support.

---

## 5. Best Practices

- Always clear callbacks and input state on close to avoid memory leaks.
- Use input validation in the Accept callback for more complex requirements.
- Use with other UI controls for multi-step dialogs or wizards.