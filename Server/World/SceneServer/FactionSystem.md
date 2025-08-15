## Description
The `FactionSystem` is a server-side system in FishMMO responsible for managing player faction data. It subscribes to faction update events, processes changes in faction standings, and broadcasts updates to the relevant player clients. The system ensures that all faction changes are validated and synchronized between the server, database, and client.

---

## API Access

### Methods
- **public override void InitializeOnce()**

	*Initializes the faction system, subscribing to faction update events.*

- **public override void Destroying()**

	*Cleans up the faction system, unsubscribing from faction update events.*

- **private void IFactionController_OnUpdateFaction(ICharacter character, Faction faction)**

	*Handles faction update events for characters, validates input, and broadcasts faction changes to the player client.*
    *character (ICharacter): The character whose faction was updated.*
    *faction (Faction): The updated faction data.*

---

## Basic Usage

### Setup
1. Requires the server to be running and the faction system to be initialized as part of the server startup.
2. The system automatically subscribes to faction update events via the `IFactionController` interface.
3. No manual registration is required unless extending or customizing faction logic.

### Example
```csharp
// Example 1: Faction update event is triggered automatically when a player's faction changes.
// The system will handle broadcasting the update to the client.
```
---

## Best Practices

- Ensure all faction templates and data are properly configured in the database.
- Use the provided event hooks to extend or customize faction logic if needed.
- Validate all input and faction data to prevent exploits or errors.
- Avoid direct manipulation of faction data outside of the controller interfaces.
