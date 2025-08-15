## Description
A UI option for toggling VSync in the FishMMO client. Provides a toggle for users to enable or disable VSync, persists the setting, and updates Unity's quality settings accordingly. Integrates with the configuration system and Unity's quality settings.

---

## API Access

### Fields
- **public Toggle VsyncToggle**

	*The UI Toggle component for enabling/disabling VSync.*

### Methods
- **public override void Initialize()**

	*Initializes the VSync setting, sets up listeners, and validates required fields. Logs an error if the toggle is missing.*

- **public override void Load()**

	*Loads the VSync value from configuration and updates the UI and quality settings. Defaults to false if not set.*

- **public override void Save()**

	*Saves the current VSync value to configuration and updates quality settings.*

---

## Basic Usage

### Setup
1. Attach `VSyncSettingOption` to a VSync option UI GameObject in the Unity Editor.
2. Assign the `VsyncToggle` field in the Inspector.
3. Ensure the configuration system is available and properly set up.

### Example
```csharp
// Example usage in a MonoBehaviour
public VSyncSettingOption vsyncOption;

void Start() {
    vsyncOption.Initialize();
    vsyncOption.Load();
}

// When the toggle value changes, Save() is called automatically.
```

---

## Best Practices

- Always assign the `VsyncToggle` in the Inspector to avoid errors.
- Use the configuration system to persist user preferences.
- Update Unity's quality settings immediately for responsive feedback.
- Validate required fields and log errors for missing references.
