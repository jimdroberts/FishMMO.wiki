# TerrainBoundary Tutorial

## Introduction

The `TerrainBoundary` component in FishMMO-Unity is a MonoBehaviour used to define and visualize terrain-based boundaries within a scene. It provides both runtime boundary data and editor gizmo visualization, making it easy to set up and debug playable areas that are based on Unity's Terrain system.

---

## Features

- **Boundary Definition:** Calculates the boundary size and offset based on the attached Terrain's data and a configurable offset.
- **Editor Visualization:** Draws wireframe and solid cube gizmos in the Unity Editor to visualize the boundary area.
- **Inclusive Boundaries:** Boundaries are inclusive—logic only applies if a player is within the defined area.
- **Inspector Integration:** Exposes terrain size and offset as readonly fields for easy inspection and debugging.

---

## Usage

### Basic Setup
- Attach `TerrainBoundary` to a GameObject with a `Terrain` component in your scene.
- Adjust the `BoundaryOffset` field to expand or contract the boundary as needed.
- The component will automatically read the terrain's size and center offset from the Terrain data.

---

### Editor Visualization
- In the Scene view, a grey wireframe cube shows the boundary at all times.
- When the object is selected, a green solid cube is drawn, and the terrain size/offset fields are updated.
- Use these gizmos to ensure your boundary matches the intended playable area.

---

### Runtime Access
- Use `GetBoundaryOffset()` and `GetBoundarySize()` to retrieve the current boundary's offset and size for gameplay logic (e.g., player containment, triggers).
- The boundary is always calculated from the object's position, terrain center, and the configured offset.

---

## Customization & Extension

- **Offset Logic:** Adjust `BoundaryOffset` to fine-tune the playable area for your scene.
- **Boundary Logic:** Extend the class to add custom checks or events when players enter/exit the boundary.
- **Visualization:** Modify gizmo colors or shapes for different types of boundaries or debugging needs.

---

## Best Practices

- Always ensure the component is attached to a GameObject with a valid `Terrain` component.
- Use the inspector's readonly fields to verify terrain data is being read correctly.
- Test boundary logic in play mode to ensure it matches your design intentions.