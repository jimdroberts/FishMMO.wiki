## Description
Enum representing possible outcomes of client authentication attempts. Used to communicate authentication status and errors to the client.

---

## API Access

### Fields
- **AccountCreated**

	*Account was successfully created.*

- **SrpVerify**

	*SRP verification step required.*

- **SrpProof**

	*SRP proof step required.*

- **InvalidUsernameOrPassword**

	*Username or password is invalid.*

- **AlreadyOnline**

	*Account is already online and cannot log in again.*

- **Banned**

	*Account is banned and cannot log in.*

- **LoginSuccess**

	*Login was successful.*

- **WorldLoginSuccess**

	*Login to the world server was successful.*

- **SceneLoginSuccess**

	*Login to the scene was successful.*

- **ServerFull**

	*Server is full and cannot accept new connections.*

---

## Basic Usage

### Setup
1. Use `ClientAuthenticationResult` to represent and check authentication outcomes in your networking logic.
2. Communicate authentication status to clients using this enum.

### Example
```csharp
// Example 1: Handling authentication result
switch (result) {
    case ClientAuthenticationResult.LoginSuccess:
        // Proceed to game
        break;
    case ClientAuthenticationResult.Banned:
        // Show banned message
        break;
}
```
---

## Best Practices

- Use clear, descriptive names for each result to avoid confusion.
- Always check authentication results before allowing access to game features.
- Document any changes to authentication logic for maintainability.
- Use enums for type safety and clarity in authentication checks.
