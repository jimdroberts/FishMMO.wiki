## Description
Represents a non-player character (NPC) in the game. Handles attribute generation, network payloads, and spawning logic for NPCs in FishMMO.

---

## API Access

### Fields
- **private static System.Random npcSeedGenerator**

	*Static random number generator for NPC attribute seed generation.*

- **private System.Random npcAttributeGenerator**

	*Random number generator for this NPC's attributes, seeded for deterministic results.*

- **private int npcAttributeSeed**

	*The seed used for attribute generation, synchronized over the network.*

- **public bool IsCharmable**

	*If true, this NPC can be charmed by players.*

- **public NPCAttributeDatabase AttributeBonuses**

	*Database of attribute bonuses for this NPC.*

- **public ObjectSpawner ObjectSpawner { get; set; }**

	*Reference to the spawner that created this NPC.*

- **public SpawnableSettings SpawnableSettings { get; set; }**

	*Settings used when spawning this NPC.*

### Methods
- **public override void OnAwake()**

	*Called when the NPC is awakened. Handles name cleanup and registration.*

- **void OnDestroy()**

	*Called when the NPC is destroyed. Unregisters from the scene object registry.*

- **public override void ReadPayload(NetworkConnection connection, Reader reader)**

	*Reads the NPC's payload from the network, including ID and attribute seed. Applies attributes and sets up model.*
    *Parameters:*
    - `connection` (NetworkConnection): The network connection.
    - `reader` (Reader): The network reader.*

- **public override void WritePayload(NetworkConnection connection, Writer writer)**

	*Writes the NPC's payload to the network, including ID and attribute seed. Ensures deterministic attribute generation on clients.*
    *Parameters:*
    - `connection` (NetworkConnection): The network connection.
    - `writer` (Writer): The network writer.*

- **public void Despawn()**

	*Despawns this NPC using the assigned ObjectSpawner.*

- **private void AddNPCAttributes()**

	*Applies attribute bonuses to this NPC using the attribute database and random generator.*

---

## Basic Usage

### Setup
1. Attach the `NPC` component to a GameObject and ensure all required components are present (AIController, BuffController, etc.).
2. Assign an `NPCAttributeDatabase` to the `AttributeBonuses` field.
3. Use the network payload methods for multiplayer synchronization.
4. Use the `Despawn` method to remove the NPC from the game.

### Example
```csharp
// Example 1: Initializing and despawning an NPC
NPC npc = ...; // Reference to the NPC instance
npc.OnAwake();
// ... gameplay logic ...
npc.Despawn();
```

---

## Best Practices

- Use a consistent attribute seed for deterministic attribute generation across networked clients.
- Always unregister NPCs from the scene object registry on destruction.
- Assign a valid `AttributeBonuses` database to control NPC stat modifications.
- Use the `Despawn` method for proper cleanup and pooling of NPCs.
