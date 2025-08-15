## Description
Dynamically overrides the Addressables remote load path at runtime. Useful for changing asset server URLs based on runtime configuration (e.g., IP discovery), enabling flexible asset delivery in FishMMO and similar Unity projects.

---

## API Access

### Fields
- **public string RuntimeBaseUrl**

	*The base URL to use for remote Addressables asset loading at runtime.*

### Methods
- **void Awake()**

	*Unity Awake message. Sets the Addressables load path override when the object is initialized.*

- **private void SetAddressablesLoadPathOverride()**

	*Sets the Addressables.ResourceManager.InternalIdTransformFunc to override remote asset load paths. Applies custom logic to redirect remote asset requests to the specified RuntimeBaseUrl.*

---

## Basic Usage

### Setup
1. Attach `DynamicAddressableLoadPathSystem` to a GameObject in your scene.
2. Set the `RuntimeBaseUrl` field to the desired remote asset server URL (e.g., discovered at runtime or via configuration).
3. On Awake, the system will override the Addressables remote load path for all HTTP/HTTPS assets.
4. Local assets are not affected and will load as usual.

### Example
```csharp
// Example 1: Setting up DynamicAddressableLoadPathSystem
var dynamicPathSystem = gameObject.AddComponent<DynamicAddressableLoadPathSystem>();
dynamicPathSystem.RuntimeBaseUrl = "http://my-asset-server.com/";

// On Awake, all remote Addressables asset requests will be redirected to the new base URL.
```
---

## Best Practices

- Set `RuntimeBaseUrl` before any Addressables asset loading occurs to ensure all requests are redirected.
- Use runtime configuration or IP discovery to dynamically determine the best asset server for each client.
- Ensure the new base URL is valid and accessible from the client environment.
- Test both remote and local asset loading to verify correct path transformation and fallback behavior.
