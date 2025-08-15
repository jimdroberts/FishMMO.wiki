## Description
UI Control for displaying a dialog with an input box, allowing the user to enter text and accept or cancel the action. Used in FishMMO client UI for text input prompts and confirmations.

---

## API Access

### Fields
- **public TMP_Text DialogueLabel**

	*Label for displaying the dialog prompt text.*

- **private Action<string> onAccept**

	*Callback invoked when the user accepts the input.*

- **private Action onCancel**

	*Callback invoked when the user cancels the dialog.*

### Methods
- **public override void OnDestroying()**

	*Called when the control is being destroyed. Clears accept and cancel callbacks.*

- **public void Open(string text, Action<string> onAccept = null, Action onCancel = null)**

	*Opens the dialog input box with the specified prompt and callbacks.*
	*Parameters: string text – Prompt text to display; Action<string> onAccept – Callback for accept action; Action onCancel – Callback for cancel action.*

- **public void OnClick_Accept()**

	*Called when the accept button is clicked. Invokes accept callback if input is valid, then hides the dialog.*

- **public void OnClick_Cancel()**

	*Called when the cancel button is clicked. Invokes cancel callback and hides the dialog.*

---

## Basic Usage

### Setup
1. Assign the required UI elements (DialogueLabel, InputField, Accept/Cancel buttons) in the Unity Inspector.
2. Attach the `UIDialogInputBox` script to a UI GameObject.
3. Optionally, set up callback methods for accept and cancel actions.
4. Call `Open()` to display the dialog with desired prompt and callbacks.

### Example
```csharp
// Example: Showing an input dialog and handling user response
public class InputDialogExample : MonoBehaviour
{
    public UIDialogInputBox inputDialog;

    public void ShowInputDialog()
    {
        inputDialog.Open(
            "Enter your character name:",
            onAccept: OnAccept,
            onCancel: OnCancel
        );
    }

    void OnAccept(string input)
    {
        // Handle input
        Debug.Log($"User entered: {input}");
    }

    void OnCancel()
    {
        // Handle cancel logic
        Debug.Log("User cancelled input.");
    }
}
```
---

## Best Practices

- Always assign all required UI references in the Inspector to avoid null reference errors.
- Use the provided `Open()` method to show the dialog and set callbacks.
- Validate user input before accepting to prevent empty or invalid values.
- Reset or clear callbacks after dialog is closed to prevent unintended behavior.
- Use descriptive prompt text to inform the user of the dialog's purpose.
