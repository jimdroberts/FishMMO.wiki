## Description
Updates the server window or console title to reflect current server status, including transport type, connection state, and client count. Supports Windows, Linux, and OSX platforms for cross-platform server monitoring in FishMMO.

---

## API Access

### Fields
- **public string Title**

	*The current window or console title for the server.*

- **public float UpdateRate**

	*How often (in seconds) to update the window title.*

- **public float NextUpdate**

	*Time remaining until the next window title update.*

### Methods
- **public override void InitializeOnce()**

	*Called once to initialize the server window title updater. Disables the component if ServerManager is not available.*

- **public override void Destroying()**

	*Called when the object is being destroyed. No custom logic implemented.*

- **void LateUpdate()**

	*Updates the window title at the specified rate while the server is running.*

- **public void UpdateWindowTitle()**

	*Updates the window or console title to reflect current server status. Uses platform-specific APIs to set the title.*

- **public string BuildWindowTitle()**

	*Builds the window title string based on server configuration, transport type, connection state, port, and client count.*
	*Returns: string - The formatted window title string.*

---

## Basic Usage

### Setup
1. Attach `ServerWindowTitleUpdater` to a server GameObject in the scene.
2. Configure the `UpdateRate` field to control how often the window title is updated.
3. The system will automatically update the window or console title with server status information at the specified interval.
4. No manual invocation is required; updates are handled automatically in LateUpdate.

### Example
```csharp
// Example 1: Configuring ServerWindowTitleUpdater
serverWindowTitleUpdater.UpdateRate = 10.0f;

// Example 2: Forcing a window title update manually
serverWindowTitleUpdater.UpdateWindowTitle();
```
---

## Best Practices

- Set `UpdateRate` to balance update frequency and performance overhead.
- Use the window title to monitor server status, transport type, and client count at a glance.
- Ensure platform-specific APIs are available for your deployment environment.
- Attach only one `ServerWindowTitleUpdater` per server process to avoid conflicts.
