# UIMinimap Tutorial

## Introduction

`UIMinimap` is a Unity UI component in FishMMO-Unity that manages the minimap display, including its dedicated camera and rendering settings. It follows the player character, provides a top-down view of the world, and ensures the minimap is always up-to-date and visually clear. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing the minimap UI in your project.

---

## Features

- Renders a top-down minimap view using a dedicated orthographic camera
- Follows the player character in real time
- Disables fog during minimap rendering for clarity
- Configurable camera settings for size, background, and clear flags
- Handles initialization, character binding, and cleanup

## Usage

### Initialization
- Attach `UIMinimap` to your minimap UI panel in the Unity Canvas.
- Assign the `MinimapCamera` field in the Inspector to the camera used for the minimap.
- The component automatically configures the camera for orthographic, top-down rendering on start.

---

### Character Binding
- On character set (`OnPostSetCharacter`), the minimap camera is positioned above the character.
- On character unset (`OnPreUnsetCharacter`), you can add cleanup logic if needed.
- The camera's position is updated every frame in `LateUpdate()` to follow the character.

---

### Rendering Logic
- `OnPreRender()`: Disables fog before the minimap camera renders.
- `OnPostRender()`: Restores the original fog state after rendering.
- The camera uses solid color clear flags and a black background for clarity.

---

## Customization & Extension

- **Camera Settings:** Adjust the orthographic size, background color, and clear flags to fit your game's needs.
- **Minimap Markers:** Extend the component to display player, NPC, or quest markers on the minimap.
- **Zoom/Pan:** Add controls for zooming or panning the minimap view.

---

## Best Practices

- Always assign a dedicated camera for the minimap and configure it for orthographic, top-down rendering.
- Disable fog and other post-processing effects for the minimap to keep it clear and readable.
- Test minimap behavior with different character positions and world layouts.

---

## Conclusion

`UIMinimap` provides a robust and extensible foundation for minimap displays in FishMMO-Unity. By following this tutorial, you can integrate, customize, and extend the minimap to enhance player navigation and situational awareness in your game.
