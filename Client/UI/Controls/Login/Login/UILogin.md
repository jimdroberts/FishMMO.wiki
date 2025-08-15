## Description
The `UILogin` class is a UI control for the FishMMO client that manages the login and registration process. It handles user input for username and password, manages sign-in and registration buttons, displays status messages, and processes authentication results from the server. It also manages UI feedback, button states, and transitions to character selection after successful login.

---

## API Access

### Fields
- **public TMP_InputField Username, Password**

	*Input fields for the username and password.*

- **public Button RegisterButton, SignInButton**

	*Buttons to register a new account and sign in to an account.*

- **public TMP_Text HandshakeMSG**

	*Text field for displaying handshake and status messages.*

- **public Action OnLoginSuccessStart, OnLoginSuccessEnd**

	*Actions called at the start and end of a successful login process.*

### Methods
- **public override void OnClientSet()**

	*Subscribes to connection and authentication events.*

- **public override void OnClientUnset()**

	*Unsubscribes from connection and authentication events.*

- **public override void OnQuitToLogin()**

	*Shows the login panel and unlocks sign-in controls when quitting to login.*

- **public override void Hide()**

	*Hides the login panel and resets handshake message.*

- **private void ClientManager_OnClientConnectionState(ClientConnectionStateArgs obj)**

	*Resets handshake message and unlocks sign-in controls when disconnected.*

- **private void ClientManager_OnReconnectFailed()**

	*Shows login panel and unlocks sign-in controls on reconnect failure.*

- **private void Authenticator_OnClientAuthenticationResult(ClientAuthenticationResult result)**

	*Handles authentication results and displays appropriate dialogs or proceeds with login success.*

- **private void OnLoginAuthenticationDialog(string errorMsg)**

	*Shows a dialog box for login/authentication errors and disconnects client.*

- **private void OnLoginSuccess()**

	*Handles successful login, updates handshake message, and starts post-login coroutine.*

- **IEnumerator OnProcessLoginSuccess()**

	*Coroutine for post-login processing, requests character list after delay.*

- **public void OnClick_OnRegister()**

	*Initiates account creation process when the register button is clicked.*

- **public void OnClick_OnOptions()**

	*Shows the options panel when the options button is clicked.*

- **public void OnClick_Login()**

	*Validates input and initiates login process when the login button is clicked.*

- **private void Connect(string handshakeMessage, string username, string password, bool isRegistration = false, string address = null, ushort port = 0)**

	*Attempts to connect to the login server with provided credentials.*

- **public void OnClick_Quit()**

	*Quits the client application when the quit button is clicked.*

- **public void SetSignInLocked(bool locked)**

	*Enables or disables sign-in controls.*

---

## Basic Usage

### Setup
1. Attach `UILogin` to a UI panel in your scene.
2. Assign all required UI references (input fields, buttons, text, etc.) in the inspector.
3. Call `OnClientSet()` when the client is ready to initialize event handlers.
4. The user can enter credentials, register, or sign in, and the UI will handle feedback and transitions.
5. Handle UI feedback and navigation using the provided methods.

### Example
```csharp
// On client ready:
uiLogin.OnClientSet();

// On client disconnect or scene change:
uiLogin.OnClientUnset();

// On login button click:
uiLogin.OnClick_Login();
```

---

## Best Practices

- Always validate user input before attempting login or registration.
- Lock sign-in controls while network requests are pending to prevent duplicate actions.
- Use dialog boxes to provide clear feedback for authentication errors.
- Clean up event subscriptions in `OnClientUnset` to avoid memory leaks.
- Use the coroutine to delay character list requests for smoother transitions.
