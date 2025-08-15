## Description
AI State for wandering behavior. NPCs move randomly within a specified radius, occasionally transitioning to idle or picking new destinations. This state provides natural, dynamic movement for NPCs, making them appear more lifelike as they explore their environment.

---

## API Access

### Fields
- **public bool AlwaysPickNewDestination**

	*If true, the NPC will always pick a new destination when possible, rather than waiting to reach the current one.*

- **public float WanderRadius**

	*The radius within which the NPC will wander from its home position.*

- **public float MaxUpdateRate**

	*If greater than the base update rate, the update rate will be randomized between the base and this value.*

### Methods
- **public override float GetUpdateRate()**

	*Returns the update rate for this state, possibly randomized if MaxUpdateRate is set higher than the base rate.*
    *Returns: float — Update rate in seconds.*

- **public override void Enter(AIController controller)**

	*Called when the state is entered. Can be used to initialize wander parameters.*
    *Parameters:*
    - `controller` (AIController): The AI controller managing this NPC.

- **public override void Exit(AIController controller)**

	*Called when the state is exited. Can be used for cleanup.*
    *Parameters:*
    - `controller` (AIController): The AI controller managing this NPC.

- **public override void UpdateState(AIController controller, float deltaTime)**

	*Called every frame while in this state. Handles wandering logic, destination picking, and transitions.*
    *Parameters:*
    - `controller` (AIController): The AI controller managing this NPC.
    - `deltaTime` (float): Time since last update.*

---

## Basic Usage

### Setup
1. Ensure the NPC GameObject has an AIController component and a valid NavMeshAgent.
2. Attach the WanderState ScriptableObject to the NPC's AI state machine.
3. Set the `WanderRadius`, `AlwaysPickNewDestination`, and `MaxUpdateRate` fields as desired in the Inspector.
4. The state will be triggered by the AI system when the NPC is set to wander.

### Example
```csharp
// Example 1: NPC Wandering Behavior
// Assume 'controller' is a reference to the AIController for the NPC.

// Enter the WanderState
wanderState.Enter(controller);

// ...in the game loop or AI update...
wanderState.UpdateState(controller, Time.deltaTime);

// When the NPC transitions out of wandering, Exit is called automatically by the AI system.
wanderState.Exit(controller);
```

---

## Best Practices

- Adjust `WanderRadius` to control how far NPCs roam from their home position.
- Use `MaxUpdateRate` to introduce natural timing variation in NPC movement.
- Combine with idle and other states for more complex AI behavior.
- Ensure the NavMesh is properly baked to avoid pathfinding issues.
