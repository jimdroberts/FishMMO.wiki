# ClientLoginAuthenticator

## Description
The `ClientLoginAuthenticator` is responsible for handling client-side authentication and registration in FishMMO. It manages secure communication with the server using RSA and AES encryption, and implements the Secure Remote Password (SRP) protocol for password authentication. This component is essential for securely logging in or registering new accounts from the client.

---

## API Access

### Fields
- **private string username**

	*The username used for authentication or registration.*

- **private string password**

	*The password used for authentication or registration.*

- **private bool register**

	*Indicates whether the client is registering a new account.*

- **private RSA rsa**

	*RSA instance for asymmetric encryption/decryption during handshake.*

- **private byte[] symmetricKey**

	*Symmetric key used for AES encryption after handshake.*

- **private byte[] iv**

	*Initialization vector for AES encryption after handshake.*

- **private ClientSrpData SrpData**

	*SRP data for secure remote password authentication.*

### Properties
- **public Client Client { get; private set; }**

	*Reference to the client instance for broadcasting messages.*

### Events
- **public event Action<ClientAuthenticationResult> OnClientAuthenticationResult**

	*Event triggered after receiving authentication result from the server.*

- **public override event Action<NetworkConnection, bool> OnAuthenticationResult**

	*Overridden authentication result event (not used on client).* 

### Methods
- **public override void InitializeOnce(NetworkManager networkManager)**

	*Initializes the authenticator with the provided network manager, registers connection state and broadcast handlers.*

- **private void OnDestroy()**

	*Disposes RSA resources when the object is destroyed.*

- **public void SetClient(Client client)**

	*Sets the client instance for broadcasting messages.*

- **public void SetLoginCredentials(string username, string password, bool register = false)**

	*Sets the login credentials for authentication or registration.*

- **private void ClientManager_OnClientConnectionState(ClientConnectionStateArgs args)**

	*Handles client connection state changes and initiates handshake when connection starts.*

- **private void OnClientServerHandshakeBroadcastReceived(ServerHandshake msg, Channel channel)**

	*Handles the server handshake broadcast, decrypts symmetric key and IV, and initiates SRP or registration.*

- **private void OnClientSrpVerifyBroadcastReceived(SrpVerifyBroadcast msg, Channel channel)**

	*Handles the SRP verify broadcast, decrypts salt and server ephemeral, and sends client proof.*

- **private void OnClientSrpSuccessBroadcastReceived(SrpSuccessBroadcast msg, Channel channel)**

	*Handles the SRP success broadcast, verifies the client session, and invokes authentication result.*

- **private void OnClientAuthResultBroadcastReceived(ClientAuthResultBroadcast msg, Channel channel)**

	*Handles the authentication result broadcast from the server and invokes the client authentication result event.*

---

## Basic Usage

### Setup
1. Attach `ClientLoginAuthenticator` to your client network manager.
2. Call `SetClient(Client client)` to assign the client instance.
3. Use `SetLoginCredentials(username, password, register)` before connecting to set credentials.
4. The authenticator will automatically handle the handshake and authentication process upon connection.

### Example
```csharp
var authenticator = new ClientLoginAuthenticator();
authenticator.SetClient(clientInstance);
authenticator.SetLoginCredentials("username", "password", false); // false for login, true for registration
```

---

## Best Practices

- Always set credentials before starting the connection.
- Subscribe to `OnClientAuthenticationResult` to handle authentication results (success/failure).
- Dispose of sensitive data (like passwords) as soon as possible.
- Ensure the client and server use matching encryption and SRP parameters.
- Handle forced disconnects gracefully to avoid leaking sensitive information.
