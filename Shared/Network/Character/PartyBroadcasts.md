## Description
Defines broadcast structures for party actions, including creation, invitations, membership changes, and rank changes. Used for networked communication of party-related events between client and server.

---

## API Access

### Fields
- **public struct PartyCreateBroadcast : IBroadcast**

	*Broadcast for creating a new party. Contains the party ID and location.*
    - *long PartyID: ID of the newly created party.*
    - *string Location: Location of the party (may be used for region or instance).*\n
- **public struct PartyInviteBroadcast : IBroadcast**

	*Broadcast for inviting a character to a party. Contains the inviter and target character IDs.*
    - *long InviterCharacterID: Character ID of the player sending the invite.*
    - *long TargetCharacterID: Character ID of the player being invited.*

- **public struct PartyAcceptInviteBroadcast : IBroadcast**

	*Broadcast for accepting a party invitation. No additional data required.*

- **public struct PartyDeclineInviteBroadcast : IBroadcast**

	*Broadcast for declining a party invitation. No additional data required.*

- **public struct PartyAddBroadcast : IBroadcast**

	*Broadcast for adding a member to a party. Contains party ID, character ID, rank, and health percentage.*
    - *long PartyID: ID of the party the member is being added to.*
    - *long CharacterID: Character ID of the member being added.*
    - *PartyRank Rank: Rank of the member within the party.*
    - *float HealthPCT: Current health percentage of the member.*

- **public struct PartyAddMultipleBroadcast : IBroadcast**

	*Broadcast for adding multiple members to a party at once. Used for bulk member addition or synchronization.*
    - *List<PartyAddBroadcast> Members: List of members to add to the party.*

- **public struct PartyLeaveBroadcast : IBroadcast**

	*Broadcast for a member leaving a party. No additional data required.*

- **public struct PartyRemoveBroadcast : IBroadcast**

	*Broadcast for removing a member from a party. Contains the member ID to be removed.*
    - *long MemberID: Member ID of the party member to remove.*

- **public struct PartyChangeRankBroadcast : IBroadcast**

	*Broadcast for changing a member's rank within a party. Contains the member ID whose rank is changing.*
    - *long MemberID: Member ID of the party member whose rank is changing.*

---

## Basic Usage

### Setup
1. Use these broadcast structs to send and receive party actions between client and server.
2. Populate the fields as required for each party operation (create, invite, add, remove, rank change, etc.).

### Example
```csharp
// Example 1: Creating a party
PartyCreateBroadcast create = new PartyCreateBroadcast {
    PartyID = 12345,
    Location = "Dungeon01"
};
networkManager.ClientManager.Broadcast(create);

// Example 2: Adding a member to a party
PartyAddBroadcast add = new PartyAddBroadcast {
    PartyID = 12345,
    CharacterID = 67890,
    Rank = PartyRank.Member,
    HealthPCT = 100.0f
};
networkManager.ClientManager.Broadcast(add);
```
---

## Best Practices

- Always validate party IDs, member IDs, and ranks before sending or processing broadcasts.
- Use bulk updates for efficient synchronization of large parties.
- Keep party logic modular and well-documented for maintainability.
- Use the provided broadcast structs for clear, type-safe network communication.
