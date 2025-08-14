# UIColorPicker Tutorial

## Introduction

`UIColorPicker` is a comprehensive color selection UI control in FishMMO-Unity. It allows users to pick colors using HSV and RGB sliders, input hexadecimal values, and see real-time updates in a preview. It is ideal for character customization, UI theming, or any feature requiring user-driven color selection.

---

## 1. What is UIColorPicker?

- Inherits from `UIControl` and provides a modal color picker dialog.
- Supports HSV (Hue, Saturation, Value) and RGB (Red, Green, Blue) color models.
- Allows direct input of hexadecimal color codes.
- Provides real-time color preview and updates all UI elements as the user interacts.

---

## 2. Key Features

- **HSV & RGB Sliders**: Adjust color using intuitive sliders for each channel.
- **Hex Input**: Enter or copy/paste color values in hex format (e.g., #FF00FF).
- **Live Preview**: See the selected color in a preview box as you adjust.
- **Cursor Picking**: Click on the HSV texture to pick a color visually.
- **Alpha Support**: Adjust transparency with an alpha slider.
- **Palette Support**: (If enabled) Manage and select from custom palettes.
- **Automatic UI Updates**: All sliders, fields, and previews stay in sync.

---

## 3. Basic Usage

### Opening the Color Picker
```csharp
uiColorPicker.SetColor(Color.red); // Set initial color
uiColorPicker.Show();
```

### Getting the Selected Color
```csharp
Color selected = uiColorPicker.Current.color;
```

### Responding to Changes
- Subscribe to slider/input events or poll the current color as needed.

---

## 4. Customization

- Assign custom slider, input, and preview UI elements in the inspector.
- Extend or override methods for custom color logic or UI feedback.
- Integrate with `UIManager` for modal stacking and Escape-to-close support.

---

## 5. Best Practices

- Use for any feature requiring user color selection (avatars, UI, effects, etc.).
- Keep UI elements in sync by always using the provided setters and update methods.
- Validate hex input for user-friendly error handling.
- Use palettes for quick access to favorite or recent colors.