## Description

The `InputManager` is a static utility class in FishMMO-Unity that centralizes and abstracts all game input handling. It provides a flexible layer over Unity's input system, supporting customizable key and axis mappings, mouse mode management, and seamless integration with UI and gameplay systems. The class allows for easy input remapping, persistent configuration, and toggling between gameplay and UI input modes.

---

## API Access

### Fields

Gets a value indicating whether the mouse cursor's visibility is currently being "forced" by an explicit call to ToggleMouseMode with `forceMouseMode = true`. When true, it suggests that the mouse mode might be locked in its current state, potentially overriding typical toggle behavior.
`public static bool ForcedMouseMode { get; private set; }`

Gets or sets the current mouse mode. When true, the cursor is visible and unlocked. When false, the cursor is hidden and locked to the center of the game window. Setting this property also manages UI interaction based on the mouse mode.
`public static bool MouseMode { get; set; }`

An event that is invoked whenever the MouseMode property is toggled. Subscribers can listen to this event to react to changes in mouse visibility and lock state. The boolean parameter indicates the new state of MouseMode (true for visible/unlocked, false for hidden/locked).
`public static event System.Action<bool> OnToggleMouseMode;`

### Methods

Resets the ForcedMouseMode flag to false, allowing the mouse mode to be toggled again via user input or other means.
`public static void ResetForcedMouseMode()`

Returns an enumerable collection of all registered virtual key names. Useful for populating UI lists or validating input.
`public static IEnumerable<string> GetVirtualKeyNames()`

Returns an enumerable collection of all registered virtual axis names.
`public static IEnumerable<string> GetVirtualAxisNames()`

In the Unity Editor, sends a simulated left mouse button click event to the center of the Game window. This can help ensure that the Game window gains focus and input is properly captured, especially after the mouse cursor is locked. This method has no effect in a built game.
`public static void ForceClickMouseButtonInCenterOfGameWindow()`

Toggles the MouseMode between visible/unlocked and hidden/locked. If `forceMouseMode` is true, this call will set ForcedMouseMode to true, indicating that the mouse mode has been explicitly controlled. If false, it will clear the force flag.
`public static void ToggleMouseMode(bool forceMouseMode = false)`

Adds or updates a virtual key mapping.
Parameters:
- `string virtualKey`: The custom string name for the virtual key (e.g., "Jump").
- `KeyCode keyCode`: The Unity KeyCode to which the virtual key is mapped.
`public static void AddKey(string virtualKey, KeyCode keyCode)`

Retrieves the KeyCode currently mapped to a given virtual key.
Parameters:
- `string virtualKey`: The custom string name of the virtual key.
Returns: The mapped KeyCode if found; otherwise, KeyCode.None.
`public static KeyCode GetKeyCode(string virtualKey)`

Checks if a virtual key is currently being held down. Equivalent to Input.GetKey(KeyCode).
Parameters:
- `string virtualKey`: The custom string name of the virtual key.
Returns: True if the mapped key is held down; otherwise, false.
`public static bool GetKey(string virtualKey)`

Checks if a virtual key was pressed down in the current frame. Equivalent to Input.GetKeyDown(KeyCode).
Parameters:
- `string virtualKey`: The custom string name of the virtual key.
Returns: True if the mapped key was pressed in the current frame; otherwise, false.
`public static bool GetKeyDown(string virtualKey)`

Checks if a virtual key was released in the current frame. Equivalent to Input.GetKeyUp(KeyCode).
Parameters:
- `string virtualKey`: The custom string name of the virtual key.
Returns: True if the mapped key was released in the current frame; otherwise, false.
`public static bool GetKeyUp(string virtualKey)`

Adds or updates a virtual axis mapping.
Parameters:
- `string virtualAxis`: The custom string name for the virtual axis (e.g., "Vertical").
- `string unityAxis`: The name of the corresponding Unity Input Manager axis (e.g., "Vertical").
`public static void AddAxis(string virtualAxis, string unityAxis)`

Retrieves the value of a virtual axis. Equivalent to Input.GetAxis(string), providing smoothed input.
Parameters:
- `string virtualAxis`: The custom string name of the virtual axis.
Returns: The axis value (typically between -1.0 and 1.0) if the axis is mapped; otherwise, 0.0f.
`public static float GetAxis(string virtualAxis)`

Retrieves the raw value of a virtual axis (without smoothing). Equivalent to Input.GetAxisRaw(string).
Parameters:
- `string virtualAxis`: The custom string name of the virtual axis.
Returns: The raw axis value (typically -1, 0, or 1) if the axis is mapped; otherwise, 0.0f.
`public static float GetAxisRaw(string virtualAxis)`

---

## Basic Usage

### Setup
- The `InputManager` class is static and does not require instantiation.
- Default key and axis mappings are initialized automatically.
- You can add or override mappings at runtime using `AddKey` and `AddAxis`.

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