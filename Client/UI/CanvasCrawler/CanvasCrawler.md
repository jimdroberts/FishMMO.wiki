## Description
The `CanvasCrawler` is a MonoBehaviour responsible for crawling a Unity Canvas and applying configuration-based settings to supported UI components in the FishMMO client. It supports a variety of UI types (e.g., Button, Image, Text, TMP components) and uses a configuration file to manage color and style settings. This component is useful for theming and dynamically updating UI elements based on user or game preferences.

---

## API Access

### Fields
- **public static Configuration Configuration**

	*The configuration object for UI settings.*

- **public static Dictionary<Type, BaseCanvasTypeSettings> CanvasSettingsMap**

	*Maps UI component types to their canvas settings handlers.*

- **public Canvas Canvas**

	*The canvas component to crawl and apply settings to.*

### Methods
- **void Awake()**

	*Unity Awake method. Initializes the canvas and configuration, loading or creating the UI configuration file as needed.*

- **void Start()**

	*Unity Start method. Begins crawling the canvas for UI components and applies settings.*

- **public static void Crawl(Canvas canvas)**

	*Crawls the given canvas, finds all child game objects, and applies settings to supported UI components. Skips objects with "Ignore" in their name.*

---

## Basic Usage

### Setup
1. Attach `CanvasCrawler` to a GameObject with a `Canvas` component.
2. On Awake, the component loads or creates the UI configuration file.
3. On Start, it crawls the canvas and applies settings to all supported UI components.
4. Use `CanvasCrawler.Crawl(canvas)` to re-apply settings at runtime if needed.

### Example
```csharp
// Attach to a Canvas GameObject
// On Start, all supported UI components will be themed automatically

// To re-apply settings at runtime:
CanvasCrawler.Crawl(myCanvas);
```

---

## Best Practices

- Use the configuration file to manage UI colors and styles for consistency.
- Extend `CanvasSettingsMap` to support additional UI component types as needed.
- Skip objects with "Ignore" in their name to prevent unwanted theming.
- Call `Crawl` after dynamically adding UI elements to ensure they receive the correct settings.
- Store configuration in a persistent location for user customization.
