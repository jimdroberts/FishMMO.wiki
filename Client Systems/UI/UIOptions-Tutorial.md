# UIOptions Tutorial

## Introduction

`UIOptions` is a Unity UI component that manages the options/settings panel in the FishMMO-Unity client. It loads, displays, and saves user-configurable settings using child `SettingOption` components, and integrates with the global configuration system. This tutorial explains its features, usage, extension points, and best practices for customizing the options workflow.

---

## Features

- Loads and saves global configuration settings
- Automatically finds and manages all child `SettingOption` components
- Initializes, loads, and saves each setting option
- Provides methods to load or save all settings at once
- Integrates with the game's configuration system for persistent settings

## Usage

### Initialization
- Attach `UIOptions` to your options/settings panel in the Unity UI.
- On starting (`OnStarting`), it loads the global configuration and initializes all child `SettingOption` components.
- Each `SettingOption` is responsible for its own UI and logic, but is managed collectively by `UIOptions`.

---

### User Interaction
- **Settings Display:** All child `SettingOption` components are automatically found and initialized.
- **Load/Save:** Use `LoadAll()` to load settings from configuration, and `SaveAll()` to persist changes.
- **Persistence:** Settings are saved to disk (except in the Unity Editor or WebGL) for future sessions.

---

### Key Methods
- `OnStarting()`: Loads configuration and initializes all setting options.
- `LoadAll()`: Loads all settings from configuration.
- `SaveAll()`: Saves all settings to configuration and disk.
- `OnDestroying()`: Cleanup (currently no implementation, but can be extended).

---

## Customization & Extension

- **Add New Settings:** Create new `SettingOption` components as children of the options panel.
- **Custom SettingOption:** Extend `SettingOption` to support new types of settings or UI controls.
- **UI Styling:** Customize the layout and appearance of the options panel and its children.
- **Advanced Logic:** Add logic to `OnDestroying()` for cleanup or to respond to panel closure.

---

## Best Practices

- Use `OnStarting()` to ensure all settings are loaded and initialized at panel open.
- Always call `SaveAll()` after making changes to persist settings.
- Keep each `SettingOption` modular and responsible for its own UI and logic.
- Test settings persistence across sessions and platforms.