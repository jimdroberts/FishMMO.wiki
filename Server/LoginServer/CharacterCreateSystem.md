## Description
`CharacterCreateSystem` handles character creation requests on the server in FishMMO. It validates input, creates new characters and their initial data, and notifies the client of the result.

---

## API Access

### Fields
- **public WorldSceneDetailsCache WorldSceneDetailsCache**

	*Cached world scene details used for validating spawn positions and initial character creation.*

- **public int MaxCharacters**

	*Maximum number of characters allowed per account.*

- **public List<AbilityTemplate> StartingAbilities**

	*List of ability templates to grant to new characters on creation.*

- **public List<BaseItemTemplate> StartingInventoryItems**

	*List of item templates to add to new characters' inventory on creation.*

- **public List<EquippableItemTemplate> StartingEquipment**

	*List of equipment templates to equip on new characters at creation.*

### Methods
- **public override void InitializeOnce()**

	*Initializes the character creation system, registering broadcast handlers for character creation requests.*

- **public override void Destroying()**

	*Cleans up the character creation system, unregistering broadcast handlers for character creation requests.*

- **private void OnServerCharacterCreateBroadcastReceived(NetworkConnection conn, CharacterCreateBroadcast msg, Channel channel)**

	*Handles broadcast to create a new character, validates input, creates character and initial data, and notifies the client.*
	*Parameters:*
		- *NetworkConnection conn: Network connection of the client.*
		- *CharacterCreateBroadcast msg: Message containing character creation data.*
		- *Channel channel: Network channel used for the broadcast.*

- **private void AddStartingAbilities(NpgsqlDbContext dbContext, long characterID, List<AbilityTemplate> startingAbilities)**

	*Adds starting abilities to the character in the database.*

- **private void AddStartingItems(NpgsqlDbContext dbContext, long characterID, List<BaseItemTemplate> startingItems)**

	*Adds starting items to the character's inventory in the database.*

- **private void AddStartingEquipment(NpgsqlDbContext dbContext, long characterID, List<EquippableItemTemplate> startingEquipment, Dictionary<int, CharacterAttributeEntity> initialAttributes)**

	*Adds starting equipment to the character in the database and updates initial attributes.*

---

## Basic Usage

### Setup
1. Attach `CharacterCreateSystem` to the login server and ensure it is initialized before accepting character creation requests.
2. The system will automatically handle incoming character creation broadcasts from clients.
3. Input is validated and initial character data is created in the database.

### Example
```csharp
// Example 1: Initialization
characterCreateSystem.InitializeOnce();

// Example 2: Cleanup on shutdown
characterCreateSystem.Destroying();
```
---

## Best Practices

- Always validate character names, race, and spawn positions before creating characters.
- Enforce maximum character limits per account.
- Clean up broadcast handlers on shutdown to prevent resource leaks.
- Use secure and consistent logic for initial character data and equipment.
