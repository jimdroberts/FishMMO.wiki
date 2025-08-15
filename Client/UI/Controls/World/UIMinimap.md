## Description
`UIMinimap` is a UI component in the FishMMO client that manages the minimap display. It controls the minimap camera, updates its position to follow the player character, and configures rendering settings such as fog and camera orientation for a top-down view.

---

## API Access

### Fields
- **public Camera MinimapCamera**

	*The camera used to render the minimap view.*

- **private bool originalFogState**

	*Stores the original global fog state before minimap rendering.*

### Methods
- **public override void OnStarting()**

	*Called when the minimap UI is starting. Initializes camera settings for minimap rendering.*

- **public override void OnPostSetCharacter()**

	*Called after the character is set. Updates minimap camera position to follow the character.*

- **public override void OnPreUnsetCharacter()**

	*Called before the character is unset. Can be used for cleanup if needed.*

- **void LateUpdate()**

	*Updates the minimap camera position every frame to follow the character.*

- **void OnPreRender()**

	*Called before the minimap camera starts rendering. Disables fog for the minimap render pass.*

- **void OnPostRender()**

	*Called after the minimap camera has finished rendering. Restores fog to its original state.*

---

## Basic Usage

### Setup
1. Attach `UIMinimap` to a UI GameObject in the Unity Editor.
2. Assign the `MinimapCamera` field in the Inspector to the camera used for the minimap.
3. Ensure the player character is set on this control for camera following.

### Example
```csharp
// Example: Using UIMinimap in a scene
UIMinimap minimap = GetComponent<UIMinimap>();
minimap.MinimapCamera = ...; // Assign Camera component
// The minimap camera will follow the player character and render a top-down view.
```
---

## Best Practices

- Always assign the `MinimapCamera` field in the Inspector to avoid null references.
- Use an orthographic camera for a true minimap effect.
- Disable fog during minimap rendering for clarity.
- Keep the minimap camera high above the player for a wide view.
