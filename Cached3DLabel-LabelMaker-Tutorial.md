# Cached3DLabel & LabelMaker Tutorial

## Introduction

`Cached3DLabel` and `LabelMaker` work together in FishMMO-Unity to provide efficient, reusable 3D world-space labels (such as floating names, damage numbers, or notifications). They use pooling for performance and offer flexible display and caching options.

---

## 1. What is Cached3DLabel?

- A MonoBehaviour representing a single 3D label in the world, using TextMeshPro for rendering.
- Supports colored text, font size, world positioning, and timed/manual caching.
- Can be reused via pooling for efficient label management.

---

## 2. What is LabelMaker?

- A singleton MonoBehaviour that manages a pool of `Cached3DLabel` instances.
- Provides static methods to display, cache, and clear 3D labels.
- Handles instantiation, reuse, and destruction of label objects for optimal performance.

---

## 3. Key Features

- **Pooling**: Labels are reused from a pool, minimizing allocations and improving performance.
- **Flexible Display**: Easily display labels with custom text, color, size, position, and duration.
- **Timed/Manual Caching**: Labels can auto-cache after a set time or be manually cached for persistent use.
- **Singleton Access**: `LabelMaker` is globally accessible for easy integration.
- **Clear Cache**: Instantly clear all cached labels when needed (e.g., scene change).

---

## 4. Basic Usage

### Displaying a 3D Label
```csharp
// Show a floating label for 2 seconds at a world position
Cached3DLabel label = LabelMaker.Display3D(
    "Hello World!",
    new Vector3(0, 2, 0),
    Color.yellow,
    2.0f, // font size
    2.0f, // persist time (seconds)
    false // auto-cache after time
);
```

### Manually Caching a Label
```csharp
// For labels you want to control manually
Cached3DLabel label = LabelMaker.Display3D("Persistent", pos, Color.white, 2f, 0f, true);
// ... later ...
LabelMaker.Cache(label);
```

### Clearing All Labels
```csharp
LabelMaker.Clear();
```

---

## 5. Best Practices

- Use pooling for all frequently created/destroyed labels (damage, names, etc.).
- Use manual caching for persistent labels (e.g., player names) and timed caching for temporary effects.
- Adjust font size and color for readability in your scene.
- Clear the label pool on scene changes to avoid leaks.