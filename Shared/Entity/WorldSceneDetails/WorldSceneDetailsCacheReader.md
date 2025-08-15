## Description
ScriptableObject responsible for reading and rebuilding world scene details from Unity scenes. Scans all configured world scenes, extracts spawn positions, boundaries, teleporters, and destinations, and populates the cache dictionary.

---

## API Access

### Methods
- **public virtual bool Rebuild(ref WorldSceneDetailsDictionary worldSceneDetailsDictionary)**

	*Scans all world scenes and rebuilds the provided scene details dictionary. Extracts spawn positions, boundaries, teleporters, and teleporter destinations from each scene.*
    *Parameters:*
    - *ref WorldSceneDetailsDictionary worldSceneDetailsDictionary: Reference to the dictionary to populate with scene details.*
    *Returns: bool (True if the rebuild process completes; otherwise, false.)*

---

## Basic Usage

### Setup
1. Create a `WorldSceneDetailsCacheReader` asset via the Unity Editor (Assets > Create > FishMMO > World Scene Details Reader).
2. Assign the asset to the `WorldSceneDetailsReaders` list in your `WorldSceneDetailsCache`.
3. Call the `Rebuild` method to scan scenes and populate the cache.

### Example
```csharp
// Example 1: Rebuilding the world scene details cache
if (worldSceneDetailsCacheReader.Rebuild(ref worldSceneDetailsCache.Scenes)) {
    // Cache was successfully rebuilt
}
```
---

## Best Practices

- Always keep your world scene paths and configuration up to date in project settings.
- Use the `Rebuild` method after making changes to scene objects or configuration.
- Ensure all required scene objects (boundaries, spawn points, teleporters) are present in each scene.
- Regularly verify that all teleporters and destinations are correctly connected after a rebuild.
