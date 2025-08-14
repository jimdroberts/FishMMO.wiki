# UICrosshair Tutorial

## Introduction

`UICrosshair` is a simple Unity UI component in FishMMO-Unity that manages the display of the crosshair on the player's screen. It automatically shows or hides the crosshair based on the current mouse mode, providing clear visual feedback for targeting and interaction. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing the crosshair UI in your project.

---

## Features

- Displays a crosshair image in the UI
- Automatically shows or hides the crosshair based on mouse mode
- Subscribes to mouse mode toggle events for real-time updates
- Simple integration with the InputManager

## Usage

### Initialization
- Attach `UICrosshair` to your crosshair UI GameObject in the Unity Canvas.
- Assign the `Image` field in the Inspector to the crosshair image component.
- The component automatically subscribes to `InputManager.OnToggleMouseMode` when started.

---

### Mouse Mode Handling
- When mouse mode is enabled (e.g., for UI interaction), the crosshair is hidden.
- When mouse mode is disabled (e.g., for gameplay/aiming), the crosshair is shown.
- The `OnToggleMouseMode(bool mouseMode)` method handles this logic and can be called directly if needed.

---

### Key Methods
- `OnStarting()`: Subscribes to mouse mode toggle events.
- `OnDestroying()`: Unsubscribes from events to prevent memory leaks.
- `OnToggleMouseMode(bool)`: Shows or hides the crosshair based on mouse mode.

---

## Customization & Extension

- **Crosshair Design:** Replace the `Image` sprite to use a custom crosshair graphic.
- **Animation/Effects:** Add animations or effects to the crosshair for feedback (e.g., hit markers, color changes).
- **Input Integration:** Extend to respond to other input events or gameplay states as needed.

---

## Best Practices

- Always unsubscribe from events in `OnDestroying()` to prevent memory leaks.
- Test crosshair visibility with all mouse mode transitions and gameplay scenarios.
- Use a clear, visible crosshair design for best player experience.