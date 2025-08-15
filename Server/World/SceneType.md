## Description
Defines the types of scenes available in the FishMMO server. Used to categorize and manage different scene behaviors and access patterns within the server infrastructure.

---

## API Access

### Enum Values
- **Unknown = 0**

	*Unknown or undefined scene type.*

- **OpenWorld**

	*Normal open world scene instance.*

- **Group**

	*Group specific scene instance.*

- **PvP**

	*Player versus Player scene instance.*

---

## Basic Usage

### Setup
1. No setup required; `SceneType` is used as a type indicator in scene management systems.
2. Used by server systems to determine scene logic and access control.
3. Referenced in database and server logic for scene categorization.

### Example
```csharp
// Example 1: Assigning a scene type
scene.Type = SceneType.OpenWorld;

// Example 2: Checking for PvP scene
if (scene.Type == SceneType.PvP)
{
    // Apply PvP-specific logic
}
```
---

## Best Practices

- Use `SceneType` to clearly distinguish between different scene categories in server logic.
- Always check for `Unknown` type to handle undefined or misconfigured scenes safely.
- Apply scene-specific logic based on the `SceneType` value for robust server behavior.
