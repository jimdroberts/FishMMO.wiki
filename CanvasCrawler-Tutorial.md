# CanvasCrawler Tutorial

## Introduction

`CanvasCrawler` is a utility MonoBehaviour in FishMMO-Unity that automates the process of applying consistent UI settings (such as colors, fonts, and layout) across all UI components in a Unity Canvas. It supports configuration-driven theming and extensible per-component settings, making it easy to maintain a unified look and feel for your MMO's UI.

---

## 1. What is CanvasCrawler?

- A MonoBehaviour that crawls a Unity Canvas and applies settings to all supported UI components.
- Uses a configuration file to define color, font, and other UI properties.
- Supports extensible per-type settings via a map of component types to handler classes.
- Can be run at startup or on demand to update the entire UI.

---

## 2. Key Features

- **Automated Theming**: Applies consistent colors, fonts, and other settings to all UI elements in a Canvas.
- **Configuration Driven**: Loads settings from a configuration file, with sensible defaults if not found.
- **Extensible Handlers**: Uses a map of UI component types to handler classes for easy extension.
- **Selective Application**: Skips objects with "Ignore" in their name to allow for opt-out.
- **Supports Many UI Types**: Works with Unity UI, TextMeshPro, and layout components.

---

## 3. Basic Usage

### Setup
1. Add the `CanvasCrawler` component to a GameObject with a `Canvas`.
2. (Optional) Place a configuration file in your working directory, or let CanvasCrawler create one with defaults.

### Applying Settings
- On `Start()`, CanvasCrawler will crawl the Canvas and apply settings to all supported UI components.
- To re-apply settings (e.g., after changing the config), call:
```csharp
CanvasCrawler.Crawl(myCanvas);
```

---

## 4. Customization & Extension

- Add new entries to `CanvasSettingsMap` to support additional UI component types.
- Implement new `BaseCanvasTypeSettings` subclasses for custom behavior.
- Edit the configuration file to change colors, fonts, and other UI properties globally.

---

## 5. Best Practices

- Use CanvasCrawler to enforce a consistent UI theme across your project.
- Exclude special-case UI elements by naming them with "Ignore".
- Extend the settings map and handlers as your UI grows.
- Regenerate or reload the configuration file as needed for rapid iteration.