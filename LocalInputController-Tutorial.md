# LocalInputController Tutorial

## Introduction

`LocalInputController` is a client-side component in FishMMO-Unity that manages all local player input, including movement, camera control, UI toggling, and interaction. It bridges Unity's input system, the MMO's UI, and the character's movement/ability systems for a seamless player experience.

---

## 1. What is LocalInputController?

- A MonoBehaviour attached to the local player's client.
- Handles keyboard, mouse, and UI input for movement, camera, and gameplay actions.
- Integrates with KinematicCharacterController (KCC) for smooth, networked movement.
- Manages UI visibility and interaction, including inventory, abilities, party, and more.
- Connects to the player's character and updates input state each frame.

---

## 2. Key Features

- **Movement Input**: Processes WASD, jump, crouch, sprint, and orientation for KCC.
- **Camera Control**: Handles mouse look, zoom, and toggling first-person/third-person views.
- **UI Management**: Toggles visibility of all major UI windows (inventory, abilities, party, etc.).
- **Interaction**: Supports interacting with world objects and interrupting abilities.
- **Input Focus Handling**: Prevents gameplay input when typing in UI or when mouse mode is active.
- **Initialization/Deinitialization**: Subscribes/unsubscribes to character input events for clean handoff.

---

## 3. Basic Usage

### Initialization
```csharp
// Attach to a GameObject and initialize with the player character
localInputController.Initialize(playerCharacter);
```

### Movement and Camera
- Movement, jump, crouch, and sprint are handled automatically via KCC input events.
- Camera look and zoom are processed in `LateUpdate()` for smooth visuals.

### UI Toggling
```csharp
// Example: Toggle inventory UI
if (InputManager.GetKeyDown("Inventory")) {
    UIManager.ToggleVisibility("UIInventory");
}
```

### Interaction
```csharp
// Interact with a target if available
if (InputManager.GetKeyDown("Interact")) {
    // ...interaction logic...
}
```

---

## 4. Best Practices

- Always check for input focus (`UIManager.InputControlHasFocus()`) before processing gameplay input.
- Use `Initialize()` and `Deinitialize()` to manage event subscriptions and avoid memory leaks.
- Customize input mappings in the InputManager for your game's needs.
- Extend or override input handling for custom gameplay features (e.g., emotes, mounts).
- Use the provided UI toggling logic to keep the player interface responsive and intuitive.