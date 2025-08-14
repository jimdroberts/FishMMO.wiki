# CharacterAttributeController Tutorial

## Introduction

`CharacterAttributeController` is a component in FishMMO-Unity that manages all character attributes and resource attributes (such as health, mana, stamina). It handles initialization, updates, dependencies, regeneration, and network synchronization, providing a flexible and extensible system for RPG-style stats.

---

## 1. What is CharacterAttributeController?

- Inherits from `CharacterBehaviour` and implements `ICharacterAttributeController`.
- Manages all non-resource (e.g., strength, agility) and resource (e.g., health, mana, stamina) attributes for a character.
- Handles initialization from a template database, value updates, and attribute dependencies.
- Integrates with the network to synchronize attribute state between server and client.

---

## 2. Key Features

- **Attribute Initialization**: Loads all attributes from a ScriptableObject database and sets up dependencies.
- **Resource Management**: Manages health, mana, stamina, and their regeneration.
- **Attribute Updates**: Supports setting, getting, and updating attribute values, both for base and resource attributes.
- **Dependency System**: Handles parent/child/dependant relationships between attributes for complex stat calculations.
- **Regeneration**: Periodically regenerates health, mana, and stamina based on regeneration attributes.
- **Network Synchronization**: Reads and writes attribute state over the network, and listens for server broadcasts to update attributes on the client.

---

## 3. Basic Usage

### Adding CharacterAttributeController to a Character
- Attach `CharacterAttributeController` to your character prefab (player or NPC).
- Assign the `CharacterAttributeTemplateDatabase` in the Inspector.

### Accessing and Modifying Attributes
```csharp
// Example: Set a non-resource attribute
attributeController.SetAttribute(templateID, value);

// Example: Set a resource attribute (e.g., health)
attributeController.SetResourceAttribute(templateID, value, currentValue);

// Example: Get current health percentage
float healthPercent = attributeController.GetHealthResourceAttributeCurrentPercentage();
```

---

## 4. Attribute Dependencies and Regeneration

- **Dependencies**: Attributes can have parent, child, and dependant relationships, allowing for derived stats (e.g., max health based on strength).
- **Regeneration**: Health, mana, and stamina are regenerated at fixed intervals based on their respective regeneration attributes.

---

## 5. Client/Server Synchronization

- **Payloads**: Reads and writes attribute state over the network for synchronization.
- **Broadcasts**: On the client, registers for attribute update broadcasts from the server.
- **State Reset**: Resets resource attributes to full on character reset or respawn.
- **Ownership**: Only the owning client receives and processes attribute updates.

---

## 6. Best Practices

- Use a template database to define all possible attributes for your game.
- Set up attribute dependencies for derived stats and complex calculations.
- Always reset resource attributes on respawn or state reset.
- Use events and broadcasts to keep UI and gameplay logic decoupled from the core attribute system.