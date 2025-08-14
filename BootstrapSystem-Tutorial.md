# BootstrapSystem Tutorial

## Introduction

The `BootstrapSystem` is a foundational class in FishMMO-Unity for managing the startup sequence of your game. It handles loading assets and scenes, tracking progress, and coordinating initialization across multiple scenes and platforms. This tutorial will guide you through understanding, configuring, and extending the `BootstrapSystem` for your own project.

---

## 1. What is BootstrapSystem?

`BootstrapSystem` is a MonoBehaviour that automates the process of loading assets and scenes in a specific order, supporting Editor, Standalone, and WebGL builds. It provides hooks for progress tracking, error handling, and custom logic, making it ideal for complex or multi-scene Unity projects.

---

## 2. When Should You Use It?

- When your game requires multiple scenes or assets to be loaded before gameplay starts.
- When you want to show a loading screen with real progress updates.
- When you need different loading strategies for Editor, Standalone, or WebGL builds.
- When you want to chain initialization logic across multiple scenes.

---

## 3. Basic Setup

### Step 1: Add BootstrapSystem to a GameObject

1. In your Unity scene, create an empty GameObject (e.g., `BootstrapManager`).
2. Attach the `BootstrapSystem` script to this GameObject.

### Step 2: Configure Assets and Scenes

- In the Inspector, you will see lists for assets and scenes to preload and postload for each build target (Editor, Standalone, WebGL).
- Add the assets and scenes you want to load at each stage.

### Step 3: Start the Bootstrap Process

Call `StartBootstrap()` on your `BootstrapSystem` instance. This is usually done from another script or after a scene loads:

```csharp
// Example: Start bootstrap after scene load
void OnSceneLoaded(Scene scene, LoadSceneMode mode)
{
    var bootstrap = FindObjectOfType<BootstrapSystem>();
    if (bootstrap != null)
        bootstrap.StartBootstrap();
}
```

---

## 4. Customizing the Bootstrap Flow

You can extend `BootstrapSystem` to add custom logic at different stages:

- **OnPreload()**: Called after preload assets/scenes are enqueued.
- **OnCompletePreload()**: Called when preload is finished.
- **OnPostLoad()**: Called after postload assets/scenes are enqueued.
- **OnCompleteProcessing()**: Called when all loading is complete.
- **OnDestroying()**: Called when the object is destroyed.

Example:

```csharp
public class MyBootstrap : BootstrapSystem
{
    public override void OnCompleteProcessing()
    {
        base.OnCompleteProcessing();
        // Custom logic, e.g., show main menu
    }
}
```

---

## 5. Advanced Usage Scenarios

- **Chained Bootstrapping**: When a scene loads another scene, any `BootstrapSystem` in the new scene will be automatically triggered.
- **Platform-Specific Loading**: Use the Editor, Standalone, and WebGL lists to optimize loading for each platform.
- **Progress Tracking**: Hook into progress callbacks to update UI loading bars.
- **Error Handling**: Logging is integrated for easier debugging.

---

## 6. Tips & Best Practices

- Always ensure each scene that needs initialization has a `BootstrapSystem`.
- Use the provided hooks to keep your initialization logic organized and modular.
- For large projects, break up loading into logical stages using pre/postload lists.