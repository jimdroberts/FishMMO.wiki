# UIFriendList Tutorial

## Introduction

`UIFriendList` is a Unity UI component that manages the player's friend list in the FishMMO-Unity client. It displays friends, updates their online status, and provides UI for adding and removing friends, integrating with the networked friend system. This tutorial explains its features, usage, extension points, and best practices for customizing the friend list UI.

---

## Features

- Dynamically displays all friends with their names and online status
- Integrates with the character's friend controller for real-time updates
- Provides UI for adding and removing friends, with confirmation dialogs
- Automatically creates and destroys UI elements as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIFriendList` to your friend list panel in the Unity UI.
- On character set (`OnPostSetCharacter`), subscribes to friend controller events for adding/removing friends.
- On character unset (`OnPreUnsetCharacter`), unsubscribes from friend controller events.
- On destroying (`OnDestroying`), cleans up all friend UI elements.

---

### User Interaction
- **Friend Display:** Each friend is represented by a `UIFriend` with name and online status.
- **Add Friend:** Click the add friend button, enter a name, and send a request. Handles validation and feedback.
- **Remove Friend:** Click the remove button, confirm the action, and send a remove request.
- **Dynamic Updates:** Friend list updates in real time as friends are added or removed.

---

### Key Methods
- `OnPostSetCharacter()` / `OnPreUnsetCharacter()`: Subscribe/unsubscribe to friend controller events.
- `FriendController_OnAddFriend(long, bool)`: Adds a friend to the UI.
- `FriendController_OnRemoveFriend(long)`: Removes a friend from the UI.
- `OnButtonAddFriend()`: Handles the add friend button click and prompts for a name.
- `OnButtonRemoveFriend(long)`: Handles the remove friend button click and prompts for confirmation.
- `OnDestroying()`: Cleans up all friend UI elements.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and status indicators to match your game's theme.
- **Friend Logic:** Extend `UIFriend` to support new interactions or visual effects.
- **Additional Features:** Add search, sorting, or filtering for large friend lists.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep friend list UI logic modular for easier maintenance and extension.
- Test with various friend counts and edge cases (no friends, many friends, etc.).