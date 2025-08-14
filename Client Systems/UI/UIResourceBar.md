# UIResourceBar Tutorial

## Introduction

`UIResourceBar` is an abstract Unity UI component in FishMMO-Unity for displaying character resources such as health, stamina, or mana. It provides a visual slider and text display for current and maximum resource values, and automatically updates in response to character attribute changes. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing resource bars in your UI.

---

## Features

- Abstract base for health, stamina, mana, or other resource bars
- Displays a slider and text for current/max values
- Subscribes to character attribute updates for real-time UI refresh
- Supports custom resource types via attribute templates
- Handles event subscription and cleanup on character change

## Usage

### Initialization
- Inherit from `UIResourceBar` to create a concrete resource bar (e.g., HealthBar, StaminaBar).
- Assign the `slider` (Unity UI Slider) and `resourceValue` (TMP_Text) fields in the Inspector.
- Set the `Template` property to the appropriate `CharacterAttributeTemplate` (e.g., Health, Stamina).

---

### Character Binding
- On character set (`OnPostSetCharacter`), subscribes to the resource attribute's update event and refreshes the UI.
- On character unset (`OnPreSetCharacter`), unsubscribes from the event and updates the UI one last time.

---

### Real-Time Updates
- The bar automatically updates when the resource value changes, reflecting the new value in both the slider and text.

---

### Key Methods
- `OnPreSetCharacter()`: Unsubscribes from attribute events and updates the bar.
- `OnPostSetCharacter()`: Subscribes to attribute events and updates the bar.
- `CharacterAttribute_OnAttributeUpdated(CharacterAttribute)`: Updates the slider and text to match the current resource value.

---

## Customization & Extension

- **Subclassing:** Create concrete resource bars (e.g., `UIHealthBar`, `UIStaminaBar`) by inheriting from `UIResourceBar` and setting the correct template.
- **UI Styling:** Customize the slider, fill, and text to match your game's theme.
- **Additional Logic:** Override methods to add effects, animations, or custom behaviors on resource change.

---

## Best Practices

- Always unsubscribe from attribute events on character change to prevent memory leaks.
- Use descriptive templates for each resource type.
- Test with edge cases (zero, max, and changing values).