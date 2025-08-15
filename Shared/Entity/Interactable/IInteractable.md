## Description
Interface for interactable objects in the scene, providing interaction logic and UI display properties. Used for NPCs, objects, and other entities that players can interact with.

---

## API Access

### Properties
- **Transform Transform { get; }**

	*The transform of the interactable object in the scene.*

- **string Name { get; }**

	*The name of the interactable object.*

- **string Title { get; }**

	*The display title for the interactable, shown in the UI.*

- **Color TitleColor { get; }**

	*The color of the title displayed for the interactable in the UI.*

### Methods
- **bool InRange(Transform transform)**

	*Returns true if the specified transform is within interaction range of this object.*
	*transform (Transform): The transform to check range against.*
	*Returns: True if in range, false otherwise.*

- **bool CanInteract(IPlayerCharacter character)**

	*Returns true if the specified player character can interact with this object.*
	*character (IPlayerCharacter): The player character attempting to interact.*
	*Returns: True if interaction is allowed, false otherwise.*

---

## Basic Usage

### Setup
1. Implement IInteractable on your NPC, object, or entity class.
2. Provide logic for interaction range, permissions, and UI display properties.
3. Use the interface methods and properties to integrate with interaction systems.

### Example
```csharp
// Example 1: Implementing IInteractable
public class MyInteractable : MonoBehaviour, IInteractable {
    public Transform Transform => transform;
    public string Name => gameObject.name;
    public string Title => "Interactable Object";
    public Color TitleColor => Color.white;
    public bool InRange(Transform t) => Vector3.Distance(transform.position, t.position) < 3f;
    public bool CanInteract(IPlayerCharacter character) => true;
}

// Example 2: Checking interaction
if (interactable.InRange(player.transform) && interactable.CanInteract(player)) {
    // Allow interaction
}
```
---

## Best Practices

- Implement all interface properties and methods for full compatibility with the interaction system.
- Use Title and TitleColor to provide clear and distinct UI feedback for different interactables.
- Ensure InRange and CanInteract logic is efficient and secure to prevent exploits.
