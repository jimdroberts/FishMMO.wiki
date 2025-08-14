# UIManager Tutorial

## Introduction

`UIManager` is a static utility class in FishMMO-Unity that centralizes the management of all UI controls. It provides registration, visibility toggling, focus management, and integration with gameplay and input systems, making it easy to build and maintain complex MMO user interfaces.

---

## 1. What is UIManager?

- A static class that manages all UI controls (windows, panels, overlays) by name.
- Handles registration, visibility, focus, and closing of UI elements.
- Integrates with the client and player character for context-aware UI.
- Supports closing UI with Escape, focus checks, and input field management.

---

## 2. Key Features

- **Registration**: Register and unregister UI controls for global access by name.
- **Visibility Management**: Show, hide, and toggle visibility of any UI control.
- **Focus Handling**: Check if any control or input field has focus, to prevent gameplay input conflicts.
- **Escape-to-Close**: Maintains a stack of UI controls that can be closed with Escape, in last-opened order.
- **Client/Character Injection**: Injects client and character references into controls for networked UI.
- **Type-Safe Access**: Retrieve controls by name and type with `TryGet<T>()`.

---

## 3. Basic Usage

### Registering and Accessing Controls
```csharp
// Register a UI control
UIManager.Register(myUIControl);

// Access a control by name and type
if (UIManager.TryGet<UIInventory>("UIInventory", out var inventoryUI)) {
    inventoryUI.Show();
}
```

### Showing, Hiding, and Toggling UI
```csharp
UIManager.Show("UIInventory");
UIManager.Hide("UIInventory");
UIManager.ToggleVisibility("UIInventory");
```

### Focus and Input Handling
```csharp
if (UIManager.ControlHasFocus()) {
    // Prevent gameplay input
}
if (UIManager.InputControlHasFocus()) {
    // Prevent movement while typing
}
```

### Escape-to-Close
```csharp
// Register a control to be closed with Escape
UIManager.RegisterCloseOnEscapeUI(myUIControl);

// Close the last opened UI with Escape
UIManager.CloseNext();
```

---

## 4. Best Practices

- Register all UI controls at startup for global access.
- Use focus checks to prevent input conflicts between UI and gameplay.
- Use the Escape-to-close stack for modal windows and overlays.
- Inject the client and character references for context-aware UI.
- Use type-safe `TryGet<T>()` for robust UI access.