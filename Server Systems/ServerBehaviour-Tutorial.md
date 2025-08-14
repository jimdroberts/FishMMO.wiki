# ServerBehaviour Tutorial

## Introduction

The `ServerBehaviour` is the abstract base class for all server-side behaviours in the FishMMO-Unity server architecture. It provides a standardized framework for registration, initialization, lifecycle management, and global access to server systems, ensuring consistent and reliable operation of all server components.

---

## Features

- **Global Registration:** Automatically registers and unregisters all derived server behaviours for global access and management.
- **Singleton Access:** Provides static methods to get or try-get registered behaviours of any type.
- **Centralized Initialization:** Supports one-time initialization of all registered behaviours with server and manager references.
- **Lifecycle Management:** Defines abstract methods for initialization (`InitializeOnce`) and destruction (`Destroying`), enforced in all derived classes.
- **Unity Integration:** Hooks into Unity's `Awake`, `OnDestroy`, and `OnApplicationQuit` for automatic registration and cleanup.
- **Server References:** Exposes references to the main `Server` and `ServerManager` for use in derived systems.

---

## Usage

### Creating a Server Behaviour
- Inherit from `ServerBehaviour` for any server-side system (e.g., `WorldServerSystem`, `KickRequestSystem`).
- Implement the abstract methods:
  - `InitializeOnce()`: One-time setup logic for your system.
  - `Destroying()`: Cleanup logic for when the system is destroyed or the application quits.

---

### Registration and Access
- All `ServerBehaviour` instances are automatically registered on `Awake` and unregistered on `OnDestroy`/`OnApplicationQuit`.
- Use `ServerBehaviour.TryGet<T>(out T instance)` or `ServerBehaviour.Get<T>()` to access any registered system globally.

---

### Initialization
- The static `InitializeOnceInternal(Server, ServerManager)` method initializes all registered behaviours, setting their server and manager references and calling their `InitializeOnce()` methods.
- The `Initialized` property indicates if a behaviour has been initialized.

---

### Lifecycle Hooks
- `Awake()`: Registers the behaviour.
- `OnDestroy()`/`OnApplicationQuit()`: Calls `Destroying()` and unregisters the behaviour.

---

## Customization & Extension

- **Custom Initialization:** Place all one-time setup logic in `InitializeOnce()` in your derived class.
- **Custom Cleanup:** Place all teardown logic in `Destroying()` to ensure resources are released and events are unsubscribed.
- **Global Access:** Use the static accessors to coordinate between systems without tight coupling.

---

## Best Practices

- Always implement both `InitializeOnce()` and `Destroying()` in derived classes.
- Use the provided registration and access patterns to avoid duplicate instances and ensure clean shutdowns.
- Unsubscribe from all events and release resources in `Destroying()` to prevent memory leaks.
- Use the `Initialized` property to guard against double initialization.