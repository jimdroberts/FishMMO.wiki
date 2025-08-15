## Description
The `BaseCanvasTypeSettings` is an abstract base class for canvas type settings handlers in the FishMMO client. It defines the interface for applying configuration-based settings to UI components and provides a utility method for parsing colors from configuration data. Derived classes implement specific logic for different UI component types.

---

## API Access

### Methods
- **public abstract void ApplySettings(object component, Configuration configuration)**

	*Applies settings from configuration to the given UI component. Must be implemented by derived classes.*

- **public Color ParseColor(string name, Configuration configuration)**

	*Parses a color from configuration using the given color name prefix (e.g., "Primary"). Returns a Unity `Color` constructed from the configuration values.*

---

## Basic Usage

### Setup
1. Inherit from `BaseCanvasTypeSettings` to create a handler for a specific UI component type.
2. Implement the `ApplySettings` method to apply configuration-based settings to the component.
3. Use `ParseColor` to retrieve color values from the configuration for consistent theming.

### Example
```csharp
public class ButtonCanvasTypeSettings : BaseCanvasTypeSettings
{
    public override void ApplySettings(object component, Configuration configuration)
    {
        var button = component as Button;
        if (button != null)
        {
            button.image.color = ParseColor("Primary", configuration);
        }
    }
}
```

---

## Best Practices

- Use `ParseColor` to ensure consistent color parsing across all UI component handlers.
- Store color and style settings in a configuration file for easy customization and theming.
- Implement derived classes for each UI component type you want to support.
- Validate component types in `ApplySettings` to avoid runtime errors.
- Use this system to centralize and automate UI theming in your project.
