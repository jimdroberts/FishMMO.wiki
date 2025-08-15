## Description
The `UIServerSelect` class is a UI control for the FishMMO client that manages the server selection screen. It handles displaying available servers, selection, refreshing the server list, and connecting to the selected server. It also manages UI feedback, button states, and processes authentication results from the server.

---

## API Access

### Fields
- **public Button ConnectToServerButton, RefreshButton**

	*Buttons to connect to the selected server and refresh the server list.*

- **public RectTransform ServerParent**

	*Parent transform for server buttons.*

- **public ServerDetailsButton ServerButtonPrefab**

	*Prefab for individual server details button.*

- **private List<ServerDetailsButton> serverList**

	*List of currently displayed server buttons.*

- **private ServerDetailsButton selectedServer**

	*The currently selected server button.*

- **public float RefreshRate**

	*How often the server list can be refreshed (seconds).* 

- **private float nextRefresh**

	*Time until next allowed refresh.*

### Methods
- **public override void OnClientSet()**

	*Registers for server list and authentication events.*

- **public override void OnClientUnset()**

	*Unregisters server list and authentication events.*

- **public override void OnDestroying()**

	*Cleans up server list when the UI is destroyed.*

- **void Update()**

	*Unity Update loop. Handles refresh timer countdown.*

- **private void Authenticator_OnClientAuthenticationResult(ClientAuthenticationResult result)**

	*Handles authentication results and displays appropriate dialogs.*

- **private void OnLoginAuthenticationDialog(string errorMsg)**

	*Shows a dialog box for login/authentication errors and returns to login screen.*

- **public void DestroyServerList()**

	*Destroys all server buttons and clears the server list.*

- **private void OnClientServerListBroadcastReceived(ServerListBroadcast msg, Channel channel)**

	*Handles incoming server list broadcast and populates server buttons.*

- **private void OnServerSelected(ServerDetailsButton button)**

	*Handles server selection and updates button colors.*

- **public void OnClick_ConnectToServer()**

	*Initiates connection to selected server when the connect button is clicked.*

- **public void OnClick_Refresh()**

	*Requests an updated server list if allowed by timer when the refresh button is clicked.*

- **public override void OnQuitToLogin()**

	*Unlocks connect button when quitting to login.*

- **public void OnClick_QuitToLogin()**

	*Returns to login screen when the quit to login button is clicked.*

- **public void OnClick_Quit()**

	*Stops coroutines and quits client when the quit button is clicked.*

- **private void SetConnectToServerLocked(bool locked)**

	*Enables or disables the connect button.*

---

## Basic Usage

### Setup
1. Attach `UIServerSelect` to a UI panel in your scene.
2. Assign all required UI references (buttons, parent, prefab, etc.) in the inspector.
3. Call `OnClientSet()` when the client is ready to initialize event handlers.
4. The user can select a server, refresh the list, and connect to the game world.
5. Handle UI feedback and navigation using the provided methods.

### Example
```csharp
// On client ready:
uiServerSelect.OnClientSet();

// On client disconnect or scene change:
uiServerSelect.OnClientUnset();

// On connect button click:
uiServerSelect.OnClick_ConnectToServer();
```

---

## Best Practices

- Always clean up event subscriptions in `OnClientUnset` and `OnDestroying` to avoid memory leaks.
- Lock the connect button while network requests are pending to prevent duplicate actions.
- Use the refresh timer to avoid spamming server list requests.
- Validate user actions before sending network requests.
- Use dialog boxes to provide clear feedback for authentication errors.
