# CinematicCamera Tutorial

## Introduction

`CinematicCamera` is a Unity MonoBehaviour in FishMMO-Unity that moves the camera along a spline path for cinematic effects, such as cutscenes, intros, or dramatic transitions. It supports smooth position and rotation interpolation, optional look-at targets, and user input to skip cinematics.

---

## 1. What is CinematicCamera?

- Moves the main camera along a spline defined by a `SplineContainer`.
- Supports adjustable speed, rotation smoothing, and optional look-at targets.
- Can be used for cutscenes, flythroughs, or any scripted camera movement.
- Allows user input to skip the cinematic if enabled.

---

## 2. Key Features

- **Spline-Based Movement**: Follows a path defined by Unity's `SplineContainer` and `Spline`.
- **Smooth Interpolation**: Gradually interpolates both position and rotation for cinematic feel.
- **LookAt Target**: Optionally rotates the camera to always face a target transform.
- **Rotation Smoothing**: Adjustable smoothing for camera rotation, with configurable start/end points.
- **Input Skip**: Optionally allows the player to skip the cinematic by pressing any key.

---

## 3. Basic Usage

### Setting Up a Cinematic Camera
1. Add the `CinematicCamera` component to a GameObject in your scene.
2. Assign a `SplineContainer` with at least one spline path.
3. Optionally, set a `LookAtTarget` for the camera to focus on during the cinematic.
4. Configure speed and smoothing parameters as needed.

### Starting a Cinematic
```csharp
StartCoroutine(cinematicCamera.MoveToNextWaypoint(() => {
    // Callback after cinematic finishes
    // e.g., enable player control, show UI, etc.
}, allowInputSkip: true));
```

---

## 4. Customization

- **Speed**: Adjust `SpeedInUnitsPerSecond` for faster or slower camera movement.
- **Rotation Smoothing**: Tune `RotationSmoothStart` and `RotationSmoothStrength` for desired cinematic effect.
- **LookAtTarget**: Assign a target to keep the camera focused on a specific object or character.
- **Skipping**: Set `allowInputSkip` to `true` to let players skip the cinematic with any key press.

---

## 5. Best Practices

- Use splines with smooth tangents for the best camera motion.
- Reset the camera (`Reset()`) before starting a new cinematic.
- Use the `onComplete` callback to transition back to gameplay or UI.
- Combine with UI fades or audio cues for more immersive cinematics.