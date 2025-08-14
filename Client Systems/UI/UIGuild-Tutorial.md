# UIGuild Tutorial

## Introduction

`UIGuild` is a Unity UI component that manages the player's guild interface in the FishMMO-Unity client. It displays guild information, member lists, and provides UI for guild management actions such as inviting, creating, and leaving a guild. This tutorial explains its features, usage, extension points, and best practices for customizing the guild UI.

---

## Features

- Displays guild name and member list with ranks and locations
- Integrates with the character's guild controller for real-time updates
- Provides UI for inviting, creating, and leaving a guild, with confirmation dialogs
- Handles guild invites and result feedback
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIGuild` to your guild panel in the Unity UI.
- On character set (`OnPostSetCharacter`), subscribes to guild controller events for invites, member changes, and results.
- On character unset (`OnPreUnsetCharacter`), unsubscribes from guild controller events.
- On destroying (`OnDestroying`), cleans up all guild member UI elements.

---

### User Interaction
- **Guild Display:** Shows the guild name and a list of members with their ranks and locations.
- **Invite to Guild:** Click the invite button, select a target or enter a name, and send an invite request.
- **Create Guild:** Click the create button, enter a name, and send a create request.
- **Leave Guild:** Click the leave button, confirm the action, and send a leave request.
- **Dynamic Updates:** Guild info and member list update in real time as changes occur.

---

### Key Methods
- `OnPostSetCharacter()` / `OnPreUnsetCharacter()`: Subscribe/unsubscribe to guild controller events.
- `GuildController_OnReceiveGuildInvite(long)`: Handles incoming guild invites and prompts the user.
- `GuildController_OnAddGuildMember(long, long, GuildRank, string)`: Adds a member to the UI and updates the guild label.
- `GuildController_OnValidateGuildMembers(HashSet<long>)`: Removes members no longer in the guild.
- `GuildController_OnRemoveMember(long)`: Removes a member from the UI.
- `GuildController_OnReceiveGuildResult(GuildResultType)`: Handles result feedback for guild actions.
- `OnButtonCreateGuild()` / `OnButtonLeaveGuild()` / `OnButtonInviteToGuild()`: Handle guild management actions and prompt for input or confirmation.
- `OnDestroying()`: Cleans up all guild member UI elements.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and status indicators to match your game's theme.
- **Guild Logic:** Extend `UIGuildMember` to support new interactions or visual effects.
- **Additional Features:** Add search, sorting, or filtering for large guilds.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep guild UI logic modular for easier maintenance and extension.
- Test with various guild sizes and edge cases (no members, many members, etc.).