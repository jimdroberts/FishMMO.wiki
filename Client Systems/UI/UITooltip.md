# UITooltip Tutorial

## Introduction

`UITooltip` is a Unity UI component in FishMMO-Unity that displays contextual information near the mouse cursor, such as item descriptions, ability details, or other helpful hints. It follows the mouse, automatically adjusts its position to stay on screen, and provides a simple interface for opening and closing tooltips. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing tooltips in your project.

---

## Features

- Displays a tooltip with customizable text near the mouse cursor
- Follows the mouse position in real time
- Automatically offsets to avoid going off-screen
- Simple API for opening and hiding tooltips
- Integrates with other UI components for dynamic tooltips

## Usage

### Initialization
- Attach `UITooltip` to a UI GameObject in your Canvas dedicated to tooltips.
- Assign the `Text` (TMP_Text) and `Background` (RectTransform) fields in the Inspector.

---

### Showing Tooltips
- Call `Open(string text)` to display the tooltip with the specified content near the mouse cursor.
- The tooltip will automatically follow the mouse and adjust its vertical offset if near the top or bottom of the screen.
- Call `Hide()` to close the tooltip when no longer needed.

---

### Key Methods
- `Update()`: Updates the tooltip's position each frame to follow the mouse and stay on screen.
- `Open(string text)`: Sets the tooltip text, positions it, and shows the tooltip.
- `Hide()`: Hides the tooltip.

---

## Customization & Extension

- **Styling:** Customize the background, text style, and layout to match your game's theme.
- **Rich Content:** Extend to support images, icons, or formatted text in tooltips.
- **Animation:** Add fade-in/out or movement animations for smoother appearance.

---

## Best Practices

- Only show tooltips when relevant to avoid cluttering the UI.
- Test tooltip positioning at all screen edges and resolutions.
- Use concise, helpful text for the best player experience.