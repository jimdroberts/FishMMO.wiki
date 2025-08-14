# InputManager Tutorial

## Introduction

`InputManager` is a static utility class in FishMMO-Unity that centralizes and abstracts all game input handling. It provides a flexible layer over Unity's input system, supporting customizable key and axis mappings, mouse mode management, and integration with UI and gameplay systems.

---

## 1. What is InputManager?

- A static class that manages all input for the client, including keyboard, mouse, and virtual axes.
- Allows for custom virtual key and axis names, making input remapping and configuration easy.
- Controls mouse visibility and lock state ("mouse mode") for seamless gameplay/UI transitions.
- Integrates with Unity's EventSystem to manage UI focus and input.

---

## 2. Key Features

- **Virtual Key Mapping**: Map custom string names (e.g., "Jump", "Inventory") to Unity `KeyCode`s for flexible input handling and rebinding.
- **Virtual Axis Mapping**: Map custom axis names to Unity Input Manager axes (e.g., "Vertical", "Horizontal").
- **Mouse Mode Management**: Toggle between gameplay (locked cursor) and UI (visible cursor) modes, with event notifications.
- **UI Integration**: Automatically manages UI selection and navigation when toggling mouse mode.
- **Configuration Support**: Loads and saves key/axis overrides from a global configuration for persistent remapping.

---

## 3. Basic Usage

### Getting Input
```csharp
// Check if a virtual key is held down
if (InputManager.GetKey("Jump")) { /* ... */ }

// Check if a virtual key was pressed this frame
if (InputManager.GetKeyDown("Inventory")) { /* ... */ }

// Get axis value (e.g., for movement)
float vertical = InputManager.GetAxis("Vertical");
```

### Mouse Mode
```csharp
// Toggle mouse mode (show/hide cursor)
InputManager.ToggleMouseMode();

// Subscribe to mouse mode changes
InputManager.OnToggleMouseMode += isVisible => { /* Update UI, etc. */ };
```

### Remapping Keys and Axes
```csharp
// Remap a virtual key
InputManager.AddKey("Jump", KeyCode.Space);

// Remap a virtual axis
InputManager.AddAxis("Horizontal", "Horizontal");
```

---

## 4. Best Practices

- Use virtual key/axis names throughout your code for maximum flexibility and easy rebinding.
- Always check for UI focus before processing gameplay input to avoid conflicts.
- Leverage the configuration system to allow players to customize their controls.
- Use `MouseMode` to manage transitions between gameplay and UI for a smooth user experience.