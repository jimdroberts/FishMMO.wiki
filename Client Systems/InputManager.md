
## Description

`InputManager` is a static utility class in FishMMO-Unity that centralizes and abstracts all game input handling for the client. It provides a flexible layer over Unity's input system, supporting customizable key and axis mappings, mouse mode management, and seamless integration with UI and gameplay systems. The class enables easy input remapping, manages mouse visibility and lock state for smooth transitions between gameplay and UI, and supports persistent configuration for player-customized controls. All input logic, including keyboard, mouse, and virtual axes, is managed through this single interface, making it ideal for scalable and maintainable input handling in MMO projects.

---

## API Access

### Fields

	Gets a value indicating whether the mouse cursor's visibility is currently being "forced" by an explicit call to ToggleMouseMode(bool) with forceMouseMode = true. When true, it suggests that the mouse mode might be locked in its current state, potentially overriding typical toggle behavior.
ForcedMouseMode : bool (public static, get; private set;)

	Gets or sets the current mouse mode. When true, the cursor is visible and unlocked. When false, the cursor is hidden and locked to the center of the game window. Setting this property also manages UI interaction based on the mouse mode.
MouseMode : bool (public static, get; set;)

	An event that is invoked whenever the MouseMode property is toggled. Subscribers can listen to this event to react to changes in mouse visibility and lock state. The boolean parameter indicates the new state of MouseMode (true for visible/unlocked, false for hidden/locked).
OnToggleMouseMode : event System.Action<bool> (public static)

### Methods

	Resets the ForcedMouseMode flag to false, allowing the mouse mode to be toggled again via user input or other means.
ResetForcedMouseMode()

	Toggles the MouseMode between visible/unlocked and hidden/locked. If forceMouseMode is true, this call will set ForcedMouseMode to true, indicating that the mouse mode has been explicitly controlled. If false, it will clear the force flag.
ToggleMouseMode(bool forceMouseMode = false)

	Adds or updates a virtual key mapping.
AddKey(string virtualKey, KeyCode keyCode)

	Retrieves the KeyCode currently mapped to a given virtual key.
GetKeyCode(string virtualKey) : KeyCode

	Checks if a virtual key is currently being held down. Equivalent to Input.GetKey(KeyCode).
GetKey(string virtualKey) : bool

	Checks if a virtual key was pressed down in the current frame. Equivalent to Input.GetKeyDown(KeyCode).
GetKeyDown(string virtualKey) : bool

	Checks if a virtual key was released in the current frame. Equivalent to Input.GetKeyUp(KeyCode).
GetKeyUp(string virtualKey) : bool

	Adds or updates a virtual axis mapping.
AddAxis(string virtualAxis, string unityAxis)

	Returns an enumerable collection of all registered virtual key names.
GetVirtualKeyNames() : IEnumerable<string>

	Returns an enumerable collection of all registered virtual axis names.
GetVirtualAxisNames() : IEnumerable<string>

	Retrieves the value of a virtual axis. Equivalent to Input.GetAxis(string), providing smoothed input.
GetAxis(string virtualAxis) : float

	Retrieves the raw value of a virtual axis (without smoothing). Equivalent to Input.GetAxisRaw(string).
GetAxisRaw(string virtualAxis) : float

	In the Unity Editor, sends a simulated left mouse button click event to the center of the Game window. This can help ensure that the Game window gains focus and input is properly captured, especially after the mouse cursor is locked. This method has no effect in a built game.
ForceClickMouseButtonInCenterOfGameWindow()

---

## Basic Usage

### Setup
- All input is managed through the static `InputManager` class. No instantiation is required.
- Configure virtual keys and axes using `AddKey` and `AddAxis` as needed.
- Subscribe to `OnToggleMouseMode` to react to mouse mode changes in your UI or gameplay systems.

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

- Use virtual key/axis names throughout your code for maximum flexibility and easy rebinding.
- Always check for UI focus before processing gameplay input to avoid conflicts.
- Leverage the configuration system to allow players to customize their controls.
- Use `MouseMode` to manage transitions between gameplay and UI for a smooth user experience.