## Description

The `InputManager` is a static utility class in FishMMO-Unity that centralizes and abstracts all game input handling. It provides a flexible layer over Unity's input system, supporting customizable key and axis mappings, mouse mode management, and seamless integration with UI and gameplay systems. This allows for easy input remapping, configuration, and smooth transitions between gameplay and UI.

---

## API Access

### Fields

#### The current mouse mode state (true if cursor is visible, false if locked).
- `public static bool MouseMode`

#### Event triggered when the mouse mode is toggled.
- `public static event Action<bool> OnToggleMouseMode`

### Methods

#### Returns true if the specified virtual key is currently held down.
- `public static bool GetKey(string keyName)`

#### Returns true if the specified virtual key was pressed this frame.
- `public static bool GetKeyDown(string keyName)`

#### Returns the value of the specified virtual axis.
- `public static float GetAxis(string axisName)`

#### Adds or remaps a virtual key to a Unity KeyCode.
- `public static void AddKey(string keyName, KeyCode keyCode)`

#### Adds or remaps a virtual axis to a Unity Input axis.
- `public static void AddAxis(string axisName, string unityAxisName)`

#### Toggles between gameplay (locked cursor) and UI (visible cursor) mouse modes.
- `public static void ToggleMouseMode()`

---

## Basic Usage

### Setup
- No explicit setup required; `InputManager` is static and ready to use.
- Configure virtual keys and axes as needed at startup.

### Code Examples

```csharp
// Check if a virtual key is held down
if (InputManager.GetKey("Jump")) { /* ... */ }

// Check if a virtual key was pressed this frame
if (InputManager.GetKeyDown("Inventory")) { /* ... */ }

// Get axis value (e.g., for movement)
float vertical = InputManager.GetAxis("Vertical");

// Toggle mouse mode (show/hide cursor)
InputManager.ToggleMouseMode();

// Subscribe to mouse mode changes
InputManager.OnToggleMouseMode += isVisible => { /* Update UI, etc. */ };

// Remap a virtual key
InputManager.AddKey("Jump", KeyCode.Space);

// Remap a virtual axis
InputManager.AddAxis("Horizontal", "Horizontal");
```

---

## Best Practices

- Use virtual key/axis names throughout your code for maximum flexibility and easy rebinding.
- Always check for UI focus before processing gameplay input to avoid conflicts.
- Leverage the configuration system to allow players to customize their controls.
- Use `MouseMode` to manage transitions between gameplay and UI for a smooth user experience.