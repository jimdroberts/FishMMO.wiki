# UIParty Tutorial

## Introduction

`UIParty` is a Unity UI component that manages the player's party interface in the FishMMO-Unity client. It displays party members, updates their status, and provides UI for party management actions such as inviting, creating, and leaving a party. This tutorial explains its features, usage, extension points, and best practices for customizing the party UI.

---

## Features

- Displays party member list with names, ranks, and health
- Integrates with the character's party controller for real-time updates
- Provides UI for inviting, creating, and leaving a party, with confirmation dialogs
- Handles party invites and result feedback
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIParty` to your party panel in the Unity UI.
- On character set (`OnPostSetCharacter`), subscribes to party controller events for invites, member changes, and results.
- On character unset (`OnPreUnsetCharacter`), unsubscribes from party controller events.
- On destroying (`OnDestroying`), cleans up all party member UI elements.

---

### User Interaction
- **Party Display:** Shows a list of party members with their names, ranks, and health.
- **Invite to Party:** Click the invite button, select a target or enter a name, and send an invite request.
- **Create Party:** Click the create button to send a create request if not already in a party.
- **Leave Party:** Click the leave button, confirm the action, and send a leave request.
- **Dynamic Updates:** Party info and member list update in real time as changes occur.

---

### Key Methods
- `OnPostSetCharacter()` / `OnPreUnsetCharacter()`: Subscribe/unsubscribe to party controller events.
- `PartyController_OnReceivePartyInvite(long)`: Handles incoming party invites and prompts the user.
- `OnPartyAddMember(long, PartyRank, float)`: Adds a member to the UI.
- `PartyController_OnValidatePartyMembers(HashSet<long>)`: Removes members no longer in the party.
- `OnPartyRemoveMember(long)`: Removes a member from the UI.
- `OnButtonCreateParty()` / `OnButtonLeaveParty()` / `OnButtonInviteToParty()`: Handle party management actions and prompt for input or confirmation.
- `OnDestroying()`: Cleans up all party member UI elements.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and status indicators to match your game's theme.
- **Party Logic:** Extend `UIPartyMember` to support new interactions or visual effects.
- **Additional Features:** Add search, sorting, or filtering for large parties.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep party UI logic modular for easier maintenance and extension.
- Test with various party sizes and edge cases (no members, many members, etc.).