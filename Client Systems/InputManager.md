## InputManager

### Description

`InputManager` is a static utility class that centralizes and abstracts all game input handling for FishMMO-Unity. It provides a robust, flexible layer over Unity's input and event systems, supporting customizable virtual key and axis mappings, mouse mode management, and seamless integration with UI and gameplay. By using virtual key/axis names, it enables easy rebinding and configuration, and manages mouse visibility and lock state for smooth transitions between gameplay and UI. The class also supports persistent configuration and notifies subscribers of mouse mode changes.

---

## API Access

### Fields & Properties

- `public static bool ForcedMouseMode { get; private set; }`  
	Gets a value indicating whether the mouse cursor's visibility is currently being "forced" by an explicit call to `ToggleMouseMode(bool)`. When true, mouse mode may be locked in its current state.

- `public static bool MouseMode { get; set; }`  
	Gets or sets the current mouse mode. When true, the cursor is visible and unlocked; when false, the cursor is hidden and locked to the center of the game window. Setting this property also manages UI interaction based on the mouse mode.

### Events

- `public static event System.Action<bool> OnToggleMouseMode`  
	Invoked whenever the `MouseMode` property is toggled. Subscribers can listen to this event to react to changes in mouse visibility and lock state. The boolean parameter indicates the new state of `MouseMode` (true for visible/unlocked, false for hidden/locked).

### Methods

- `public static void ResetForcedMouseMode()`  
	Resets the `ForcedMouseMode` flag to false, allowing the mouse mode to be toggled again via user input or other means.

- `public static void ToggleMouseMode(bool forceMouseMode = false)`  
	Toggles the `MouseMode` between visible/unlocked and hidden/locked. If `forceMouseMode` is true, sets `ForcedMouseMode` to true.

- `public static void AddKey(string virtualKey, KeyCode keyCode)`  
	Adds or updates a virtual key mapping. The custom string name (e.g., "Jump") is mapped to a Unity `KeyCode`.

- `public static KeyCode GetKeyCode(string virtualKey)`  
	Retrieves the `KeyCode` currently mapped to a given virtual key. Returns `KeyCode.None` if not found.

- `public static bool GetKey(string virtualKey)`  
	Checks if a virtual key is currently being held down. Equivalent to `Input.GetKey(KeyCode)`.

- `public static bool GetKeyDown(string virtualKey)`  
	Checks if a virtual key was pressed down in the current frame. Equivalent to `Input.GetKeyDown(KeyCode)`.

- `public static bool GetKeyUp(string virtualKey)`  
	Checks if a virtual key was released in the current frame. Equivalent to `Input.GetKeyUp(KeyCode)`.

- `public static void AddAxis(string virtualAxis, string unityAxis)`  
	Adds or updates a virtual axis mapping. The custom string name (e.g., "Vertical") is mapped to a Unity Input Manager axis.

- `public static float GetAxis(string virtualAxis)`  
	Retrieves the value of a virtual axis (smoothed). Equivalent to `Input.GetAxis(string)`.

- `public static float GetAxisRaw(string virtualAxis)`  
	Retrieves the raw value of a virtual axis (no smoothing). Equivalent to `Input.GetAxisRaw(string)`.

- `public static IEnumerable<string> GetVirtualKeyNames()`  
	Returns an enumerable collection of all registered virtual key names.

- `public static IEnumerable<string> GetVirtualAxisNames()`  
	Returns an enumerable collection of all registered virtual axis names.

---

## Basic Usage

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

## Best Practices

- Use virtual key/axis names throughout your code for maximum flexibility and easy rebinding.
- Always check for UI focus before processing gameplay input to avoid conflicts.
- Leverage the configuration system to allow players to customize their controls.
- Use `MouseMode` to manage transitions between gameplay and UI for a smooth user experience.