# WorldSceneSystem Tutorial

## Introduction

The `WorldSceneSystem` is a core server-side component in FishMMO-Unity responsible for managing player connections, scene assignment, and queueing for both open world and instanced scenes. It coordinates with the database and other server systems to ensure players are assigned to the correct scene, handles authentication, and manages scene load balancing.

---

## Features

- **Scene Assignment:** Assigns players to open world or instanced scenes based on their character state and database information.
- **Queue Management:** Maintains queues for players waiting to join scenes, ensuring smooth transitions and load balancing.
- **Authentication Integration:** Hooks into the authentication system to process scene assignment after login.
- **Database Synchronization:** Updates and queries scene and character data in the database for accurate state management.
- **Connection Tracking:** Tracks all waiting and active connections, providing a total connection count for monitoring and scaling.
- **Fallback Logic:** Automatically falls back to open world scenes if instanced scene assignment fails.

---

## Usage

### Initialization
- Call `InitializeOnce()` to set up the system:
  - Subscribes to authentication and connection events.
  - Prepares internal data structures for queue and connection management.

---

### Scene Assignment Flow
1. **Authentication:** On successful authentication, the system determines if the player should join an instanced or open world scene.
2. **Instance Handling:** If the character is flagged as being in an instance, the system checks for a valid instance and assigns the player if possible.
3. **Open World Handling:** If no valid instance is found, or the player is not flagged for an instance, they are queued for an open world scene.
4. **Queue Processing:** Periodically, the system processes queues, assigns players to available scenes, and enqueues new scene load requests as needed.

---

### Queue Management
- Uses dictionaries to map connections to scenes and vice versa for both open world and instance queues.
- Methods like `AddToQueue` and `RemoveFromQueue` manage these mappings efficiently.

---

### Database Operations
- Interacts with services like `SceneService`, `SceneServerService`, and `CharacterService` to:
  - Query available scenes and their status.
  - Update character scene handles.
  - Enqueue or delete scene load requests.

---

### Connection Handling
- Handles connection state changes to remove disconnected players from queues.
- Provides a `Kick` method to remove invalid or problematic connections.

---

## Customization & Extension

- **Max Clients per Scene:** Adjust `MAX_CLIENTS_PER_INSTANCE` or configure per-scene limits in `WorldSceneDetailsCache`.
- **Queue Update Rate:** Modify `waitQueueRate` to control how often queues are processed.
- **Event Hooks:** Extend or override event handlers (e.g., authentication result, connection state) for custom logic.
- **Database Integration:** Integrate with custom database logic by modifying service calls.

---

## Best Practices

- Always validate connections and account names before processing scene assignments.
- Monitor and tune queue rates and max client settings for optimal server performance.
- Clean up all event subscriptions in `Destroying()` to prevent memory leaks.
- Use logging to track scene assignment, queue processing, and connection issues.