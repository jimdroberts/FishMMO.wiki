# MainBootstrapSystem Tutorial

## Introduction

`MainBootstrapSystem` is the central entry point for initializing, configuring, and gracefully shutting down your FishMMO-Unity project. It extends `BootstrapSystem` and adds advanced features such as version management, logging configuration, and robust shutdown handling. This tutorial will walk you through its purpose, setup, and customization.

---

## 1. What is MainBootstrapSystem?

`MainBootstrapSystem` is a specialized bootstrapper that:
- Initializes the logging system and loads configuration files.
- Loads and verifies the game version from assets or files.
- Handles platform-specific startup logic for both client and server builds.
- Manages graceful shutdown, including async cleanup and logging system shutdown.

---

## 2. When Should You Use It?

- As the main entry point for your game's initialization sequence.
- When you need to ensure logging, versioning, and resource management are set up before any gameplay logic runs.
- When you want to handle shutdowns cleanly, including saving logs and releasing resources.

---

## 3. Basic Setup

### Step 1: Add MainBootstrapSystem to Your Scene

1. Create an empty GameObject (e.g., `MainBootstrapManager`).
2. Attach the `MainBootstrapSystem` script to this GameObject.
3. Assign the `VersionConfig` asset in the Inspector.
4. Optionally, set the `configFileName` for your logging configuration.

### Step 2: Automatic Startup

- `MainBootstrapSystem` automatically calls `StartBootstrap()` in its `Awake()` method, so no manual trigger is needed.

---

## 4. Customizing Initialization

- **Logging**: The system loads and initializes logging from a JSON config file. You can customize the logger and its settings.
- **Version Management**: It loads the game version from a `VersionConfig` asset or a `version.txt` file, and checks for mismatches.
- **Scene Loading**: Depending on the build (server or client), it enqueues the appropriate initial scene for loading.

---

## 5. Graceful Shutdown

- Handles both synchronous (Editor) and asynchronous (Standalone) shutdown flows.
- Saves logging configuration and shuts down the logging system before quitting.
- Cleans up graphics and releases addressable assets.
- Hooks into Unity's `Application.wantsToQuit` and Editor play mode changes to ensure cleanup always runs.

---

## 6. Extending MainBootstrapSystem

You can subclass `MainBootstrapSystem` to add custom logic at any stage of the initialization or shutdown process. For example:

```csharp
public class CustomMainBootstrap : MainBootstrapSystem
{
    public override void OnPreload()
    {
        base.OnPreload();
        // Custom analytics, network setup, etc.
    }
}
```

---

## 7. Usage Scenarios

- **Centralized Startup**: Use as the first script to run, ensuring all systems are initialized before gameplay.
- **Robust Logging**: Guarantee that all logs are captured and saved, even during shutdown or crashes.
- **Version Control**: Prevent mismatches between asset and file versions, reducing deployment errors.
- **Editor and Runtime Safety**: Handles both Editor play mode and runtime quits, so cleanup always happens.