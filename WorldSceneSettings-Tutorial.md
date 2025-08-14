# WorldSceneSettings Tutorial

## Introduction

The `WorldSceneSettings` component in FishMMO-Unity is a flexible MonoBehaviour for configuring scene-specific settings such as client limits, transition visuals, day/night cycles, and object activations. It enables designers and developers to control the environment, visuals, and gameplay experience for each world scene in the MMO.

---

## Features

- **Client Limit:** Set the maximum number of clients allowed in the scene (`MaxClients`).
- **Scene Transition Visuals:** Assign a transition image (`SceneTransitionImage`) to display when entering the scene.
- **Fog and Visual Effects:** Configure default fog settings via the `DefaultSceneFog` delegate.
- **Day/Night Cycle:** Enable or disable the day/night cycle, set durations, and assign skybox materials for day and night.
- **Object Activation:** Specify objects to enable/disable or fade in/out based on the time of day (day, night, rotating, fading objects).
- **Automatic State Management:** Handles object activation, rotation, and fading automatically based on the current in-game time.

---

## Usage

### Basic Setup
- Attach `WorldSceneSettings` to your scene's root GameObject.
- Configure the inspector fields:
  - `MaxClients`: Maximum players allowed in the scene.
  - `SceneTransitionImage`: Sprite to show during scene transitions.
  - `DayNightCycle`: Enable/disable the day/night system.
  - `DayCycleDuration`/`NightCycleDuration`: Set durations (in seconds) for day and night.
  - `DaySkyboxMaterial`/`NightSkyBoxMaterial`: Assign skybox materials for each cycle.
  - Assign objects to `RotateObjects`, `DayObjects`, `NightObjects`, `DayFadeObjects`, and `NightFadeObjects` as needed.

---

### Day/Night Cycle
- The component automatically tracks the in-game time and updates the environment:
  - Activates/deactivates objects for day/night.
  - Rotates specified objects smoothly over the cycle.
  - Fades objects in/out at transitions using the `FadeThreshold`.
  - Lerp skybox materials for smooth visual transitions (client-side only).

---

### Customization
- Use the `DefaultSceneFog` delegate to trigger custom fog or visual effects on scene load/transition.
- Adjust `FadeThreshold` for faster or slower object fading.
- Extend the script to add more environmental effects or triggers as needed.

---

## Best Practices

- Assign only relevant objects to each list to avoid unnecessary updates.
- Use high-quality skybox materials for seamless transitions.
- Test day/night transitions to ensure all objects and effects behave as expected.
- For server builds, ensure that client-only visual code is excluded (already handled with `#if !UNITY_SERVER`).