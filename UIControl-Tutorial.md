# UIControl Tutorial

## Introduction

`UIControl` is the abstract base class for all UI elements in FishMMO-Unity. It provides a comprehensive foundation for window/panel management, including visibility, focus, input handling, drag-and-drop, and integration with the UIManager and input systems.

---

## 1. What is UIControl?

- An abstract MonoBehaviour that all UI windows, panels, and overlays inherit from.
- Handles registration with `UIManager`, visibility toggling, focus, and input field management.
- Supports drag-and-drop, screen clamping, and tab navigation between input fields.
- Integrates with the client and player character for context-aware UI.

---

## 2. Key Features

- **Visibility Management**: Show, hide, and toggle UI elements, with support for always-open and close-on-escape modes.
- **Focus Handling**: Tracks focus state, pointer events, and input field focus for robust UI interaction.
- **Drag-and-Drop**: Optional drag support with screen clamping to prevent windows from leaving the screen.
- **Input Field Navigation**: Tab between input fields, with automatic focus cycling.
- **Client/Character Injection**: Receives client and character references for networked UI.
- **Escape-to-Close**: Registers with `UIManager` for closing with Escape, in last-opened order.
- **Type-Safe Naming**: Each control is accessible by its GameObject name.

---

## 3. Basic Usage

### Creating a Custom UI Control
```csharp
public class UIInventory : UIControl {
    public override void OnStarting() {
        // Custom initialization
    }
}
```

### Showing, Hiding, and Toggling
```csharp
myUIControl.Show();
myUIControl.Hide();
myUIControl.ToggleVisibility();
```

### Drag-and-Drop
- Enable `CanDrag` in the inspector to allow the window to be dragged.
- Optionally enable `ClampToScreen` to keep the window within screen bounds.

### Input Field Navigation
- Add `TMP_InputField` components as children for automatic tab navigation.
- Use Tab to cycle between input fields.

---

## 4. Best Practices

- Inherit from `UIControl` for all major UI windows and panels.
- Use the `StartOpen`, `IsAlwaysOpen`, and `CloseOnEscape` flags to control window behavior.
- Register controls with `UIManager` for global access and Escape-to-close support.
- Use focus and input field checks to prevent gameplay input conflicts.
- Override `OnStarting`, `OnClientSet`, and `OnDestroying` for custom logic.