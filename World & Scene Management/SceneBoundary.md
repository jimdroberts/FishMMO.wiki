# SceneBoundary Tutorial

## Introduction

The `SceneBoundary` component in FishMMO-Unity is a MonoBehaviour used to define and visualize simple, box-shaped boundaries within a scene. It provides both runtime boundary data and editor gizmo visualization, making it easy to set up and debug playable areas or restricted zones in any scene.

---

## Features

- **Boundary Definition:** Allows you to specify the size of the boundary directly in the inspector (`BoundarySize`).
- **Editor Visualization:** Draws wireframe and solid cube gizmos in the Unity Editor to visualize the boundary area.
- **Inclusive Boundaries:** Boundaries are inclusive—logic only applies if a player is within the defined area.
- **Simple Offset:** The boundary's offset is always the object's position, making placement intuitive.

---

## Usage

### Basic Setup
- Attach `SceneBoundary` to any GameObject in your scene.
- Set the `BoundarySize` field in the inspector to define the size of the boundary box.
- Position the GameObject to place the boundary where needed.

---

### Editor Visualization
- In the Scene view, a grey wireframe cube shows the boundary at all times.
- When the object is selected, a green solid cube is drawn for clearer visualization.
- Use these gizmos to ensure your boundary matches the intended playable or restricted area.

---

### Runtime Access
- Use `GetBoundaryOffset()` and `GetBoundarySize()` to retrieve the current boundary's offset and size for gameplay logic (e.g., player containment, triggers, area checks).
- The boundary is always calculated from the object's position and the configured size.

---

## Customization & Extension

- **Boundary Logic:** Extend the class to add custom checks or events when players enter/exit the boundary.
- **Visualization:** Modify gizmo colors or shapes for different types of boundaries or debugging needs.

---

## Best Practices

- Use clear and consistent naming for boundary GameObjects to avoid confusion in complex scenes.
- Test boundary logic in play mode to ensure it matches your design intentions.
- Use multiple `SceneBoundary` components for complex or multi-zone scenes.