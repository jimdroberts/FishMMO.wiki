# UIDropdown Tutorial

## Introduction

`UIDropdown` is a flexible dropdown UI control in FishMMO-Unity that allows you to dynamically add buttons and toggles to a context menu or dropdown panel. It supports custom callbacks, automatic cleanup, and integrates with the UIControl and UIManager systems for consistent MMO UI behavior.

---

## 1. What is UIDropdown?

- Inherits from `UIControl` and provides a context menu or dropdown panel.
- Supports adding buttons and toggles at runtime, each with their own callback.
- Automatically positions itself at the mouse cursor when shown.
- Cleans up all UI elements and listeners when hidden.

---

## 2. Key Features

- **Dynamic Button/Toggle Creation**: Add buttons and toggles with custom names and callbacks.
- **Automatic Cleanup**: Destroys all buttons/toggles and removes listeners when hidden.
- **Focus Handling**: Hides itself when focus is lost (integrates with `OnLoseFocus`).
- **Prefab-Based**: Uses prefabs for buttons and toggles for easy customization.
- **Mouse Positioning**: Appears at the current mouse position for context-sensitive menus.

---

## 3. Basic Usage

### Showing the Dropdown
```csharp
// Show the dropdown at the mouse position
uiDropdown.Show();
```

### Adding Buttons and Toggles
```csharp
// Add a button with a click callback
uiDropdown.AddButton("Delete", () => Debug.Log("Delete clicked!"));

// Add a toggle with a state change callback
uiDropdown.AddToggle("Enable", isOn => Debug.Log($"Toggle is now: {isOn}"));
```

### Cleanup
- All buttons and toggles are destroyed and listeners removed when the dropdown is hidden.
- The dropdown hides itself automatically when focus is lost.

---

## 4. Customization

- Assign custom button and toggle prefabs for different styles.
- Extend or override methods for custom dropdown logic or appearance.
- Integrate with `UIManager` for modal stacking and Escape-to-close support.

---

## 5. Best Practices

- Always use prefabs for buttons and toggles to ensure consistent styling.
- Use focus and cleanup logic to prevent memory leaks or stale UI.
- Add buttons/toggles before showing the dropdown for best user experience.
- Use unique names for each button/toggle to avoid conflicts.