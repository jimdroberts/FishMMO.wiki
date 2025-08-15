## Description
AI state for moving behind a target. Handles movement, rotation, and state transitions for NPCs.

---

## API Access

### Fields
- **public float BehindDistance**

	*Distance behind the target to move.*

- **public float RotationSpeed**

	*Speed at which the AI rotates to face the target.*

### Methods
- **public override void Enter(AIController controller)**

	*Called when entering the GetBehind state. Calculates and sets destination behind the target.*
	*Parameters:*
		- AIController controller: The AI controller.*

- **public override void Exit(AIController controller)**

	*Called when exiting the GetBehind state. Can be used to stop movement or reset parameters.*
	*Parameters:*
		- AIController controller: The AI controller.*

- **public override void UpdateState(AIController controller, float deltaTime)**

	*Called every frame to update the GetBehind state. Handles rotation and destination checks.*
	*Parameters:*
		- AIController controller: The AI controller.
		- float deltaTime: Frame time.*

- **private Vector3 CalculateBehindPosition(Vector3 aiPosition, Vector3 targetPosition, Vector3 targetForward)**

	*Calculates the position behind the target based on its forward direction and desired distance.*
	*Parameters:*
		- Vector3 aiPosition: Current AI position.
		- Vector3 targetPosition: Target's position.
		- Vector3 targetForward: Target's forward direction.*
	*Returns:*
		- Vector3: Position behind the target.*

---

## Basic Usage

### Setup
1. Create a new GetBehindState asset via the Unity Editor (Assets > Create > FishMMO > Character > NPC > AI > GetBehind State).
2. Assign the state to an AIController for NPCs that require behind-the-target movement.
3. Adjust BehindDistance and RotationSpeed as needed for your NPC behavior.

### Example
```csharp
// Example 1: Assigning the GetBehind state to an AI controller
AIController ai = ...;
GetBehindState getBehindState = ...;
ai.ChangeState(getBehindState);

// Example 2: Customizing behind distance and rotation speed
getBehindState.BehindDistance = 7.0f;
getBehindState.RotationSpeed = 10.0f;
```
---

## Best Practices

- Adjust BehindDistance and RotationSpeed for different NPC types and behaviors.
- Use CalculateBehindPosition to ensure the AI moves to the correct position relative to the target.
- Transition to appropriate states when the target is lost or the destination is reached.
- Document custom AI state logic for maintainability and clarity.
