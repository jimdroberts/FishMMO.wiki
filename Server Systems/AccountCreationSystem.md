# AccountCreationSystem Tutorial

## Introduction

`AccountCreationSystem` is a server-side component in FishMMO-Unity responsible for handling account creation requests from clients. It manages the secure reception, decryption, validation, and database insertion of new account credentials, and communicates the result back to the client. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing account creation logic in your MMO server.

---

## Features

- Registers and handles account creation requests from clients
- Decrypts credentials using per-connection encryption data
- Validates and creates new accounts in the server database
- Broadcasts authentication results back to the client
- Cleans up event handlers on system destruction

## Usage

### Initialization
- `AccountCreationSystem` is typically attached to the login server as a `ServerBehaviour`.
- On initialization (`InitializeOnce()`), it registers a handler for `CreateAccountBroadcast` messages from clients.
- On destruction (`Destroying()`), it unregisters the handler to prevent memory leaks.

---

### Account Creation Flow
- When a client sends a `CreateAccountBroadcast`, the server:
  1. Retrieves encryption data for the connection.
  2. Decrypts the username, salt, and verifier from the message.
  3. Attempts to create the account in the database using `AccountService.TryCreate`.
  4. Broadcasts the result (`ClientAuthenticationResult`) back to the client.
- If encryption data is missing, the client is disconnected for security.

---

### Key Methods
- `InitializeOnce()`: Registers the account creation broadcast handler.
- `Destroying()`: Unregisters the handler for cleanup.
- `OnServerCreateAccountBroadcastReceived(NetworkConnection, CreateAccountBroadcast, Channel)`: Handles the full account creation process, including decryption, validation, and response.

---

## Customization & Extension

- **Validation:** Add custom username/password validation or additional account fields as needed.
- **Security:** Integrate additional security checks or rate limiting to prevent abuse.
- **Events/Logging:** Add logging or events for account creation attempts and results.

---

## Best Practices

- Always decrypt credentials server-side and validate all input before database insertion.
- Unregister broadcast handlers on destruction to avoid memory leaks.
- Disconnect clients if encryption/session data is missing or invalid.
- Test account creation with various edge cases (duplicate usernames, invalid data, etc.).