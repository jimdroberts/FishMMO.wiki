## Description
Manages scene server node services, including scene loading/unloading, heartbeat updates to the world server, and synchronization with the database. Tracks all scene instances, handles connection and character events, and maintains up-to-date scene state for the FishMMO server infrastructure.

---

## API Access

### Fields
- **private LocalConnectionState serverState**

	*Current connection state of the server.*

- **public WorldSceneDetailsCache WorldSceneDetailsCache**

	*Cache of world scene details, including max clients per scene.*

- **private long id**

	*Database ID for this scene server instance.*

- **private bool locked**

	*Indicates whether the scene server is locked (not accepting new connections).* 

- **private float nextPulse**

	*Time remaining until the next heartbeat pulse.*

- **public float PulseRate**

	*Interval (in seconds) between heartbeat pulses to the database.*

- **public readonly Dictionary<long, Dictionary<string, Dictionary<int, SceneInstanceDetails>>> WorldScenes**

	*Maps world server IDs to scene names and handles, tracking all loaded scene instances.*

- **public readonly Dictionary<int, string> SceneNameByHandle**

	*Maps scene handles to scene names for quick lookup.*

- **private Dictionary<long, SceneEntity> pendingScenes**

	*Tracks pending scene load requests by scene ID.*

### Properties
- **public long ID**

	*Gets the database ID for this scene server instance.*

### Methods
- **public override void InitializeOnce()**

	*Initializes the scene server system, registers the server in the database, and subscribes to connection and scene events.*

- **public override void Destroying()**

	*Unsubscribes from events and deletes scene data from the database when the system is destroyed.*

- **private void ServerManager_OnServerConnectionState(ServerConnectionStateArgs args)**

	*Handles changes in the server's connection state.*
	*args: ServerConnectionStateArgs - Connection state arguments.*

- **private void CharacterSystem_OnDisconnect(NetworkConnection conn, IPlayerCharacter character)**

	*Handles character disconnect events, adjusting scene character counts.*
	*conn: NetworkConnection - Network connection.*
	*character: IPlayerCharacter - Player character that disconnected.*

- **private void CharacterSystem_OnAfterLoadCharacter(NetworkConnection conn, IPlayerCharacter character)**

	*Handles character load events, adjusting scene character counts.*
	*conn: NetworkConnection - Network connection.*
	*character: IPlayerCharacter - Player character that loaded.*

- **private void AdjustSceneCharacterCount(long worldServerID, string sceneName, int sceneHandle, int amount)**

	*Adjusts the character count for a specific scene instance.*
	*worldServerID: long - World server ID.*
	*sceneName: string - Scene name.*
	*sceneHandle: int - Scene handle.*
	*amount: int - Amount to adjust by (+1 or -1).* 

- **void LateUpdate()**

	*Unity LateUpdate callback. Periodically sends heartbeat pulses to the database and processes scene state.*

- **private void ProcessSceneLoadRequest(SceneEntity sceneEntity)**

	*Processes a single scene load request from the database, pre-caching and loading the scene.*
	*sceneEntity: SceneEntity - Scene entity to process.*

- **private void SceneManager_OnLoadEnd(SceneLoadEndEventArgs args)**

	*Handles scene load completion events, updating mappings and database state.*
	*args: SceneLoadEndEventArgs - Scene load end event arguments.*

- **private void ProcessScene(Scene scene, SceneType sceneType, long worldServerID)**

	*Adds a loaded scene to the world scene mappings and sets up physics ticking.*
	*scene: Scene - The loaded Unity scene.*
	*sceneType: SceneType - Type of the scene.*
	*worldServerID: long - World server ID.*

- **public void SceneManager_OnUnloadEnd(SceneUnloadEndEventArgs args)**

	*Handles scene unload completion events, removing scene mappings and cleaning up.*
	*args: SceneUnloadEndEventArgs - Scene unload end event arguments.*

- **public bool TryGetSceneInstanceDetails(long worldServerID, string sceneName, int sceneHandle, out SceneInstanceDetails instanceDetails)**

	*Attempts to get scene instance details for a given world server, scene name, and handle.*
	*worldServerID: long - World server ID.*
	*sceneName: string - Scene name.*
	*sceneHandle: int - Scene handle.*
	*instanceDetails: out SceneInstanceDetails - Output instance details.*
	*Returns: bool - True if found, false otherwise.*

- **public bool TryLoadSceneForConnection(NetworkConnection connection, SceneInstanceDetails instance)**

	*Attempts to load a scene for a connection if it is valid and loaded.*
	*connection: NetworkConnection - Network connection.*
	*instance: SceneInstanceDetails - Scene instance details.*
	*Returns: bool - True if scene was loaded for the connection, false otherwise.*

- **public void UnloadSceneForConnection(NetworkConnection connection, string sceneName)**

	*Unloads a scene for a connection by scene name.*
	*connection: NetworkConnection - Network connection.*
	*sceneName: string - Name of the scene to unload.*

- **public void UnloadScene(int handle)**

	*Unloads a scene by handle and removes its details from the database and server.*
	*handle: int - Scene handle to unload.*

---

## Basic Usage

### Setup
1. Requires FishNet networking, FishMMO server infrastructure, and a configured database connection.
2. Attach the SceneServerSystem to a server GameObject. Ensure WorldSceneDetailsCache is assigned and database settings are configured in GlobalSettings.
3. Set PulseRate and any other configuration in the Inspector or via script as needed.
4. The system initializes itself on startup, registering with the database and subscribing to all required events.

### Example
```csharp
// Example 1: Registering and using SceneServerSystem
// Attach SceneServerSystem to a server GameObject and ensure dependencies are set up.
// The system will automatically register itself and manage scene state.

void Start()
{
    // SceneServerSystem will initialize automatically if attached and enabled.
}

// Example 2: Manually unloading a scene by handle
// Unload a scene and remove its details from the database.

sceneServerSystem.UnloadScene(sceneHandle);
```
---

## Best Practices

- Always ensure WorldSceneDetailsCache is up to date and contains all valid scene names.
- Use the PulseRate setting to balance database update frequency and server performance.
- Handle scene load failures gracefully and provide user feedback if a scene cannot be loaded.
- Clean up all event subscriptions and database entries on shutdown to prevent resource leaks.
- Use TryGetSceneInstanceDetails and TryLoadSceneForConnection to safely interact with scene instances.
