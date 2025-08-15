## Description
Defines broadcast structures for authentication-related network messages, including account creation, handshake, SRP verification, proof, and authentication results. Used for secure client-server communication during authentication.

---

## API Access

### Fields
- **public struct CreateAccountBroadcast : IBroadcast**

	*Broadcast sent by the client to create a new account, containing SRP username, salt, and verifier.*
    - *byte[] Username: SRP username as a byte array.*
    - *byte[] Salt: SRP salt for password hashing.*
    - *byte[] Verifier: SRP verifier for password authentication.*

- **public struct ClientHandshake : IBroadcast**

	*Broadcast sent by the client to initiate a handshake, containing the public key.*
    - *byte[] PublicKey: Client's public key for encryption handshake.*

- **public struct ServerHandshake : IBroadcast**

	*Broadcast sent by the server to complete the handshake, containing encryption key and IV.*
    - *byte[] Key: Server's encryption key.*
    - *byte[] IV: Server's initialization vector for encryption.*

- **public struct SrpVerifyBroadcast : IBroadcast**

	*Broadcast sent by the client to verify SRP authentication, containing salt and public ephemeral value.*
    - *byte[] S: SRP salt value.*
    - *byte[] PublicEphemeral: SRP public ephemeral value.*

- **public struct SrpProofBroadcast : IBroadcast**

	*Broadcast sent by the client to prove SRP authentication, containing the proof value.*
    - *byte[] Proof: SRP proof value for authentication.*

- **public struct SrpSuccessBroadcast : IBroadcast**

	*Broadcast sent by the server to indicate successful SRP authentication, containing proof and result.*
    - *byte[] Proof: SRP proof value for successful authentication.*
    - *ClientAuthenticationResult Result: Result of client authentication.*

- **public struct ClientAuthResultBroadcast : IBroadcast**

	*Broadcast sent by the server to communicate the result of client authentication.*
    - *ClientAuthenticationResult Result: Result of client authentication.*

---

## Basic Usage

### Setup
1. Use these broadcast structs to send and receive authentication-related messages between client and server.
2. Populate the fields as required for each authentication step (account creation, handshake, SRP verification, etc.).

### Example
```csharp
// Example 1: Sending a CreateAccountBroadcast
CreateAccountBroadcast broadcast = new CreateAccountBroadcast {
    Username = Encoding.UTF8.GetBytes("player1"),
    Salt = GenerateSalt(),
    Verifier = GenerateVerifier()
};
networkManager.ClientManager.Broadcast(broadcast);

// Example 2: Handling authentication result
void OnClientAuthResult(ClientAuthResultBroadcast result) {
    if (result.Result == ClientAuthenticationResult.Success) {
        // Authentication succeeded
    }
}
```
---

## Best Practices

- Always use secure, random values for salts, keys, and proofs in authentication messages.
- Validate all received data before processing authentication steps.
- Use the provided broadcast structs for clear, type-safe network communication.
- Keep authentication logic modular and well-documented for maintainability.
