## Description
Represents the status of a scene in the FishMMO server lifecycle. Used to track and manage the loading, readiness, and failure states of scenes within the server infrastructure.

---

## API Access

### Enum Values
- **Pending = 0**

	*Scene is pending and has not started loading yet.*

- **Loading**

	*Scene is currently loading.*

- **Ready**

	*Scene is fully loaded and ready.*

- **Failed**

	*Scene failed to load.*

---

## Basic Usage

### Setup
1. No setup required; `SceneStatus` is used as a status indicator in scene management systems.
2. Used by server systems to track and respond to scene state changes.
3. Referenced in database and server logic for scene lifecycle management.

### Example
```csharp
// Example 1: Checking scene status
if (scene.Status == SceneStatus.Ready)
{
    // Proceed with player assignment or gameplay logic
}

// Example 2: Setting scene status after loading
scene.Status = SceneStatus.Loading;
```
---

## Best Practices

- Use `SceneStatus` to clearly communicate scene lifecycle state between server systems.
- Always check for `Ready` status before allowing player entry or gameplay in a scene.
- Handle `Failed` status gracefully and provide feedback or recovery logic as needed.
