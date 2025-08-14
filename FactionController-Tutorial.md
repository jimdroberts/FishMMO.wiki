# FactionController Tutorial

## Introduction

`FactionController` is a component in FishMMO-Unity that manages a character's faction standings, alliances, and hostilities. It tracks reputation with multiple factions, determines relationships (ally, neutral, enemy), and synchronizes faction data across the network, supporting complex MMO-style social and PvP systems.

---

## 1. What is FactionController?

- Inherits from `CharacterBehaviour` and implements `IFactionController`.
- Tracks all faction standings for a character using dictionaries keyed by faction template ID.
- Manages allied, neutral, and hostile factions, and supports aggressive state toggling.
- Integrates with the network to synchronize faction state between server and client.

---

## 2. Key Features

- **Faction Tracking**: Maintains dictionaries for all, allied, neutral, and hostile factions.
- **Alliance & Hostility**: Determines relationships with other characters (ally, neutral, enemy) based on faction standings, party, and guild.
- **Aggression**: Supports an `IsAggressive` flag to force enemy status regardless of faction.
- **Network Synchronization**: Reads and writes faction state over the network, and listens for server broadcasts to update factions on the client.
- **Reputation Adjustment**: Supports adding, setting, and adjusting faction values, including percentage-based adjustments for PvP and PvE events.

---

## 3. Basic Usage

### Adding FactionController to a Character
- Attach `FactionController` to your character prefab (player or NPC).
- Assign the `RaceTemplate` in the Inspector for initial faction setup.

### Adjusting Faction Standing
```csharp
// Example: Add reputation to a faction
templateController.Add(factionTemplate, amount);

// Example: Set a faction value directly
templateController.SetFaction(factionTemplate.ID, value);
```

### Determining Alliance Level
```csharp
FactionAllianceLevel level = factionController.GetAllianceLevel(otherFactionController);
Color color = factionController.GetAllianceLevelColor(otherFactionController);
```

---

## 4. Client/Server Synchronization

- **Payloads**: Reads and writes faction state over the network for synchronization.
- **Broadcasts**: On the client, registers for faction update broadcasts from the server.
- **State Reset**: Clears all faction data on character reset or respawn.
- **Ownership**: Only the owning client receives and processes faction updates.

---

## 5. Best Practices

- Use the `RaceTemplate` to define initial faction standings for each character type.
- Use the `IsAggressive` flag for PvP, hostile NPCs, or special events.
- Always clear/reset faction state on character respawn or state reset.
- Use alliance level and color methods for UI and targeting logic.
- Register/unregister network broadcasts only for the owning client to avoid duplicate events.