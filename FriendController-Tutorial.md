# FriendController Tutorial

## Introduction

`FriendController` is a component in FishMMO-Unity that manages a character's friend list, including adding, removing, and synchronizing friends across the network. It provides a simple, event-driven system for MMO-style social features.

---

## 1. What is FriendController?

- Inherits from `CharacterBehaviour` and implements `IFriendController`.
- Tracks a set of friend IDs for the character.
- Handles adding and removing friends, and synchronizes friend data between server and client.
- Exposes events for friend addition and removal, making it easy to connect to UI and other systems.

---

## 2. Key Features

- **Friend Management**: Supports adding and removing friends by unique ID.
- **Event-Driven**: Exposes events for friend addition and removal, including online status.
- **Network Synchronization**: Listens for server broadcasts to update the friend list on the client.
- **State Reset**: Clears the friend list on character reset or respawn.

---

## 3. Basic Usage

### Adding FriendController to a Character
- Attach `FriendController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Adding and Removing Friends
```csharp
// Example: Add a friend by ID
friendController.AddFriend(friendID);

// Example: Listen for friend addition/removal events
friendController.OnAddFriend += (id, online) => { /* Update UI */ };
friendController.OnRemoveFriend += (id) => { /* Update UI */ };
```

---

## 4. Client/Server Synchronization

- **Broadcasts**: On the client, registers for friend add/remove broadcasts from the server.
- **State Reset**: Clears all friends on character reset or respawn.
- **Ownership**: Only the owning client receives and processes friend updates.

---

## 5. Best Practices

- Use unique IDs for each friend to avoid duplicates.
- Always clear/reset the friend list on character respawn or state reset.
- Use events to keep UI and gameplay logic decoupled from the core friend system.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.