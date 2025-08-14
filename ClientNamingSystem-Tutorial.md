# ClientNamingSystem Tutorial

## Introduction

`ClientNamingSystem` is a static utility in FishMMO-Unity that manages the mapping between unique IDs and names for characters and objects on the client. It handles network requests and caching for name/ID lookups, enabling efficient and user-friendly display of names in the MMO client.

---

## 1. What is ClientNamingSystem?

- A static class that maps IDs to names (and vice versa) for characters and other entities.
- Handles network broadcasts to resolve names and IDs from the server.
- Caches mappings locally for fast lookup and persistence between sessions.
- Supports asynchronous callbacks for when name/ID data becomes available.

---

## 2. Key Features

- **ID-to-Name Lookup**: Retrieve a name for a given ID, with automatic server requests if not cached.
- **Name-to-ID Lookup**: Retrieve an ID for a given name, with server fallback if not cached.
- **Network Integration**: Registers for naming broadcasts and handles responses from the server.
- **Caching & Persistence**: Saves and loads mappings to disk (outside the Unity Editor) for fast startup and reduced network usage.
- **Callback Support**: Allows multiple requests for the same name/ID to be combined and resolved together.

---

## 3. Basic Usage

### Initialization and Cleanup
```csharp
// Initialize with the client instance
ClientNamingSystem.Initialize(client);

// Clean up on shutdown
ClientNamingSystem.Destroy();
```

### Resolving Names and IDs
```csharp
// Get a name for a given ID (asynchronous)
ClientNamingSystem.SetName(NamingSystemType.CharacterName, characterId, name => {
    Debug.Log($"Character name: {name}");
});

// Get an ID for a given name (asynchronous)
ClientNamingSystem.GetCharacterID("PlayerName", id => {
    Debug.Log($"Character ID: {id}");
});
```

---

## 4. Best Practices

- Always use the provided async callbacks to handle name/ID resolution, as data may not be immediately available.
- Call `Initialize()` at client startup and `Destroy()` on shutdown to manage network handlers and cache.
- Use the caching system to minimize network requests and improve performance.
- Extend or adapt for additional naming systems (e.g., guilds, pets) by using `NamingSystemType`.