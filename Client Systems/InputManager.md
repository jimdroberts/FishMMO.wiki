## Description

The `InputManager` is a static utility class in FishMMO-Unity that centralizes and abstracts all game input handling. It provides a flexible layer over Unity's input system, supporting customizable key and axis mappings, mouse mode management, and seamless integration with UI and gameplay systems. The class enables remapping, persistent configuration, and smooth transitions between gameplay and UI input modes, making it ideal for projects requiring robust and flexible input management.

---

## API Access

### Fields

- **ForcedMouseMode**  
	Gets a value indicating whether the mouse cursor's visibility is currently being "forced" by an explicit call to `ToggleMouseMode(bool)` with `forceMouseMode = true`. When true, it suggests that the mouse mode might be locked in its current state, potentially overriding typical toggle behavior.

- **MouseMode**  
	Gets or sets the current mouse mode. When true, the cursor is visible and unlocked. When false, the cursor is hidden and locked to the center of the game window. Setting this property also manages UI interaction based on the mouse mode.

- **OnToggleMouseMode**  
	An event that is invoked whenever the `MouseMode` property is toggled. Subscribers can listen to this event to react to changes in mouse visibility and lock state. The boolean parameter indicates the new state of `MouseMode` (true for visible/unlocked, false for hidden/locked).

### Methods

- **ResetForcedMouseMode()**  
	Resets the `ForcedMouseMode` flag to false, allowing the mouse mode to be toggled again via user input or other means.

- **ForceClickMouseButtonInCenterOfGameWindow()**  
	In the Unity Editor, sends a simulated left mouse button click event to the center of the Game window. This can help ensure that the Game window gains focus and input is properly captured, especially after the mouse cursor is locked. This method has no effect in a built game.

- **GetVirtualKeyNames()**  
	Returns an enumerable collection of all registered virtual key names. Useful for populating UI lists or validating input.

- **GetVirtualAxisNames()**  
	Returns an enumerable collection of all registered virtual axis names.

- **ToggleMouseMode(bool forceMouseMode = false)**  
	Toggles the `MouseMode` between visible/unlocked and hidden/locked.  
	`forceMouseMode`: If true, this call will set `ForcedMouseMode` to true, indicating that the mouse mode has been explicitly controlled. If false, it will clear the force flag.

- **AddKey(string virtualKey, KeyCode keyCode)**  
	Adds or updates a virtual key mapping.  
	`virtualKey`: The custom string name for the virtual key (e.g., "Jump").  
	`keyCode`: The Unity `KeyCode` to which the virtual key is mapped.

- **GetKeyCode(string virtualKey)**  
	Retrieves the `KeyCode` currently mapped to a given virtual key.  
	`virtualKey`: The custom string name of the virtual key.  
	Returns the mapped `KeyCode` if found; otherwise, `KeyCode.None`.

- **GetKey(string virtualKey)**  
	Checks if a virtual key is currently being held down. Equivalent to `Input.GetKey(KeyCode)`.

- **GetKeyDown(string virtualKey)**  
	Checks if a virtual key was pressed down in the current frame. Equivalent to `Input.GetKeyDown(KeyCode)`.

- **GetKeyUp(string virtualKey)**  
	Checks if a virtual key was released in the current frame. Equivalent to `Input.GetKeyUp(KeyCode)`.

- **AddAxis(string virtualAxis, string unityAxis)**  
	Adds or updates a virtual axis mapping.  
	`virtualAxis`: The custom string name for the virtual axis (e.g., "Vertical").  
	`unityAxis`: The name of the corresponding Unity Input Manager axis.

- **GetAxis(string virtualAxis)**  
	Retrieves the value of a virtual axis. Equivalent to `Input.GetAxis(string)`.

- **GetAxisRaw(string virtualAxis)**  
	Retrieves the raw value of a virtual axis (without smoothing). Equivalent to `Input.GetAxisRaw(string)`.

---

## Basic Usage

### Setup

- No instantiation required; all methods and properties are static.
- Default key and axis mappings are initialized automatically.
- Optionally, override mappings via configuration.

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