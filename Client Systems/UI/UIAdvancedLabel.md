# UIAdvancedLabel Tutorial

## Introduction

`UIAdvancedLabel` is a flexible, animated label component in FishMMO-Unity for displaying advanced on-screen text effects. It supports fading, movement, bouncing, and custom styling, making it ideal for notifications, damage numbers, floating text, and more.

---

## 1. What is UIAdvancedLabel?

- A MonoBehaviour that displays a label with advanced effects (fade, move, bounce) using Unity's GUI system.
- Supports custom text, color, font, size, and animation parameters.
- Can be created and positioned dynamically at runtime.
- Integrates with UIManager to hide during loading or reconnect screens.

---

## 2. Key Features

- **Fading**: Optionally fades the label in and out over its lifetime.
- **Movement**: Optionally moves the label upward as it fades.
- **Bouncing**: Supports a bounce effect for extra visual impact.
- **Custom Styling**: Set font, size, color, alignment, and more.
- **Dynamic Creation**: Create and initialize labels at runtime for any purpose.
- **Auto-Hide**: Hides itself when its lifetime expires or when certain UI screens are visible.

---

## 3. Basic Usage

### Creating a Label
```csharp
// Create a floating, fading label at runtime
UIAdvancedLabel.Create(
    "+100 XP",           // Text
    FontStyle.Bold,      // Font style
    myFont,              // Font
    24,                  // Font size
    Color.yellow,        // Color
    2.0f,                // Lifetime (seconds)
    true,                // Fade color
    true,                // Move upward
    new Vector2(0, 0)    // Pixel offset
);
```

### Updating or Customizing
- Use `SetText()`, `SetColor()`, or `ChangeFont()` to update the label after creation.
- Use `SetPosition()` to move the label in world or screen space.

---

## 4. Customization

- Adjust fade, movement, and bounce parameters for different effects.
- Use different fonts, sizes, and colors for various label types (damage, healing, alerts, etc.).
- Integrate with UIManager to hide labels during loading or reconnect screens.

---

## 5. Best Practices

- Use for temporary, animated text (damage, XP, notifications, etc.).
- Clean up labels by letting them auto-hide after their lifetime.
- Avoid using for static UI text; use TextMeshPro or UIControl for that.
- Pool labels if creating many per frame for performance.