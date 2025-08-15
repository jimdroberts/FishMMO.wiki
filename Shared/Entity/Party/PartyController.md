## Description
Controller for managing party membership, invites, and rank for a character. Handles network broadcasts and event invocation in FishMMO.

---

## API Access

### Fields
- **public long ID { get; set; }**

	*The unique ID of the party or party member.*

- **public PartyRank Rank { get; set; }**

	*The rank of the character within the party (e.g., leader, member).* 

### Methods
- **public override void OnStartCharacter()**

	*Called when the character starts. Registers broadcast listeners for party events if owner.*

- **public override void OnStopCharacter()**

	*Called when the character stops. Unregisters broadcast listeners for party events if owner.*

- **public void OnClientPartyCreateBroadcastReceived(PartyCreateBroadcast msg, Channel channel)**

	*Handles broadcast when the server successfully creates the character's party. Sets party ID and rank, then invokes OnPartyCreated.*
    *Parameters:*
    - `msg` (PartyCreateBroadcast): The broadcast message containing party info.
    - `channel` (Channel): The network channel.*

- **public void OnClientPartyInviteBroadcastReceived(PartyInviteBroadcast msg, Channel channel)**

	*Handles broadcast when the character receives an invitation to join a party.*
    *Parameters:*
    - `msg` (PartyInviteBroadcast): The broadcast message containing inviter info.
    - `channel` (Channel): The network channel.*

- **public void OnClientPartyAddBroadcastReceived(PartyAddBroadcast msg, Channel channel)**

	*Handles broadcast when a new party member is added. Updates local party ID and rank if the member is the local character.*
    *Parameters:*
    - `msg` (PartyAddBroadcast): The broadcast message containing member info.
    - `channel` (Channel): The network channel.*

- **public void OnClientPartyAddMultipleBroadcastReceived(PartyAddMultipleBroadcast msg, Channel channel)**

	*Handles broadcast when multiple party members are added. Validates the new set of party members and invokes add for each.*
    *Parameters:*
    - `msg` (PartyAddMultipleBroadcast): The broadcast message containing multiple members.
    - `channel` (Channel): The network channel.*

- **public void OnClientPartyLeaveBroadcastReceived(PartyLeaveBroadcast msg, Channel channel)**

	*Handles broadcast when the local client leaves the party. Resets party ID and rank, then invokes OnLeaveParty.*
    *Parameters:*
    - `msg` (PartyLeaveBroadcast): The broadcast message for leaving party.
    - `channel` (Channel): The network channel.*

- **public void OnClientPartyRemoveBroadcastReceived(PartyRemoveBroadcast msg, Channel channel)**

	*Handles broadcast when a party member is removed. Invokes OnRemovePartyMember event.*
    *Parameters:*
    - `msg` (PartyRemoveBroadcast): The broadcast message for removing member.
    - `channel` (Channel): The network channel.*

---

## Basic Usage

### Setup
1. Attach the `PartyController` component to a character GameObject.
2. Handle the events to manage party creation, invites, membership, and rank changes.
3. Use the provided methods to process network broadcasts and update party state.

### Example
```csharp
// Example 1: Handling party creation and invites
partyController.OnClientPartyCreateBroadcastReceived(msg, channel);
partyController.OnClientPartyInviteBroadcastReceived(msg, channel);

// Example 2: Handling party member addition and removal
partyController.OnClientPartyAddBroadcastReceived(msg, channel);
partyController.OnClientPartyRemoveBroadcastReceived(msg, channel);
```

---

## Best Practices

- Always update the `ID` and `Rank` properties to reflect the current party state.
- Register and unregister broadcast listeners only when the character is owned by the local client.
- Use the provided events to trigger UI updates and gameplay logic for party changes.
- Validate party membership using the `OnValidatePartyMembers` event when handling multiple member updates.
