# AccountManager Tutorial

## Introduction

`AccountManager` is a static server-side utility class in FishMMO-Unity that manages the mapping between network connections and account data. It is responsible for tracking which connections are associated with which accounts, handling encryption/session data, and supporting secure authentication flows. This tutorial explains its features, usage, extension points, and best practices for integrating and customizing account management in your server logic.

---

## Features

- Maps network connections to account names and vice versa
- Stores and manages encryption/session data for each connection
- Supports secure remote password (SRP) authentication flows
- Provides methods for adding, retrieving, and removing account and connection data
- Ensures proper cleanup of mappings on disconnect or logout

## Usage

### Initialization
- `AccountManager` is static and does not require instantiation.
- Used by the server's authenticator and other server systems to manage account state.

---

### Account and Connection Management
- **Add Connection Encryption Data:** Use `AddConnectionEncryptionData(connection, publicKey)` to store encryption/session keys for a new connection.
- **Add Connection Account:** Use `AddConnectionAccount(connection, accountName, publicClientEphemeral, salt, verifier, accessLevel)` to associate a connection with an account and initialize SRP data.
- **Remove Connection Account:** Use `RemoveConnectionAccount(connection)` to clean up all mappings for a connection on disconnect.
- **Remove Account Connection:** Use `RemoveAccountConnection(accountName)` to clean up all mappings for an account name.

---

### Data Retrieval
- `GetConnectionEncryptionData(connection, out encryptionData)`: Retrieve encryption/session data for a connection.
- `GetConnectionAccountData(connection, out accountData)`: Retrieve account data for a connection.
- `GetAccountNameByConnection(connection, out accountName)`: Get the account name associated with a connection.
- `GetConnectionByAccountName(accountName, out connection)`: Get the connection associated with an account name.

---

### SRP State Management
- `TryUpdateSrpState(connection, requiredState, nextState)`: Atomically update the SRP authentication state for a connection.
- Overload allows for a success callback to run custom logic after state change.

---

## Customization & Extension

- **Additional Data:** Extend the dictionaries to store more per-connection or per-account data as needed.
- **Custom Authentication:** Integrate with other authentication or session management systems.
- **Events/Callbacks:** Add events for account login, logout, or state changes for more reactive server logic.

---

## Best Practices

- Always remove connection/account mappings on disconnect to prevent memory leaks.
- Use aggressive inlining for performance-critical methods.
- Keep authentication and account management logic modular and testable.