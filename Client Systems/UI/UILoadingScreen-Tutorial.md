# UILoadingScreen Tutorial

## Introduction

`UILoadingScreen` is a UI control in FishMMO-Unity that displays a loading screen with a progress bar and background image during scene transitions, reconnects, or other loading operations. It integrates with the network and scene management systems to provide real-time feedback to the player.

---

## 1. What is UILoadingScreen?

- Inherits from `UIControl` and provides a modal loading overlay.
- Shows a progress bar, background image, and optional scene-specific artwork.
- Listens to scene loading, unloading, and reconnect events to show/hide itself automatically.
- Updates progress in real time as scenes load or network reconnects occur.

---

## 2. Key Features

- **Progress Bar**: Displays loading progress (0-100%) for scene transitions or network operations.
- **Background Image**: Shows a default or scene-specific image during loading.
- **Scene Integration**: Subscribes to scene manager events for automatic display and updates.
- **Reconnect Handling**: Shows loading screen during reconnect attempts and hides on failure.
- **Event-Driven**: Automatically responds to progress updates and scene events.
- **Customizable**: Assign your own images, progress bar, and scene details in the inspector.

---

## 3. Basic Usage

### Automatic Usage
- The loading screen will show/hide automatically during scene loads, unloads, and reconnects if properly hooked up in the UI and client systems.

### Manual Show/Hide
```csharp
uiLoadingScreen.Show();  // Show loading screen
uiLoadingScreen.Hide();  // Hide loading screen
```

### Progress Updates
- The progress bar is updated automatically via event handlers.
- You can also call `OnProgressUpdate(float progress)` to update manually if needed.

---

## 4. Customization

- Assign a custom progress bar, background image, and scene details cache in the inspector.
- Use different images for different scenes by populating the `WorldSceneDetailsCache`.
- Extend or override event handlers for custom loading logic or UI feedback.

---

## 5. Best Practices

- Integrate with your scene and network managers for seamless loading feedback.
- Use high-quality images for immersive loading screens.
- Keep the loading UI responsive and informative to improve user experience.
- Hide the loading screen as soon as loading is complete for a smooth transition.