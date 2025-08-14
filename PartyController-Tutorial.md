# PartyController Tutorial

## Introduction

`PartyController` is a core component in FishMMO-Unity responsible for managing party membership, invitations, and ranks for a character. It handles network broadcasts, event invocation, and provides hooks for UI and gameplay systems to react to party changes in real time.

---

## 1. What is PartyController?

- Inherits from `CharacterBehaviour` and implements `IPartyController`.
- Manages the party state for a character, including joining, leaving, inviting, and tracking party members.
- Listens for network broadcasts to keep the local party state synchronized with the server and other clients.
- Exposes events for UI and gameplay systems to respond to party changes.

---

## 2. Key Features

- **Event-Driven**: Provides events for party creation, invites, member addition/removal, and party validation.
- **Network Integration**: Registers and handles network broadcasts for all major party actions.
- **Rank Management**: Tracks the character's party rank (e.g., leader, member, none).
- **Member Tracking**: Maintains party member IDs and health percentages for UI and logic.
- **Extensible**: Designed to be extended or connected to UI, chat, and gameplay systems.

---

## 3. Basic Usage

### Subscribing to Party Events
```csharp
partyController.OnPartyCreated += location => { /* Show party UI, etc. */ };
partyController.OnReceivePartyInvite += inviterId => { /* Show invite popup */ };
partyController.OnAddPartyMember += (id, rank, hpPct) => { /* Update party list */ };
partyController.OnRemovePartyMember += id => { /* Remove from UI */ };
partyController.OnLeaveParty += () => { /* Hide party UI */ };
```

### Handling Party State
- Access the current party ID and rank:
```csharp
long partyId = partyController.ID;
PartyRank rank = partyController.Rank;
```

---

## 4. Network Synchronization

- On the client, `PartyController` registers for party-related broadcasts when the character is owned by the local player.
- Handles the following broadcasts:
  - `PartyCreateBroadcast`: Party created, set ID and rank.
  - `PartyInviteBroadcast`: Received an invite.
  - `PartyAddBroadcast`: New member added.
  - `PartyAddMultipleBroadcast`: Multiple members added (e.g., on join).
  - `PartyLeaveBroadcast`: Local character left the party.
  - `PartyRemoveBroadcast`: Member removed from party.
- Unregisters broadcasts when the character is stopped.

---

## 5. Best Practices

- Always subscribe/unsubscribe to events in your UI or gameplay scripts to avoid memory leaks.
- Use the provided events to keep your UI and logic decoupled from the networking layer.
- Extend `PartyController` if you need custom party logic (e.g., loot rules, party chat integration).
- Use the `OnValidatePartyMembers` event to keep your local party list in sync with the server.