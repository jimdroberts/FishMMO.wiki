# UIAbilities Tutorial

## Introduction

`UIAbilities` is a Unity UI component that manages the display and interaction of player abilities in the FishMMO-Unity client. It dynamically creates, updates, and organizes ability buttons for the player character, supporting multiple ability tabs and integration with the character's ability controller. This tutorial explains its features, usage, extension points, and best practices for customizing the abilities UI.

---

## Features

- Dynamically displays player abilities, known abilities, and ability events
- Supports tabbed navigation between different ability types
- Integrates with the character's ability controller for real-time updates
- Automatically creates and destroys ability buttons as needed
- Handles tooltips, icons, and ability descriptions
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIAbilities` to your abilities panel in the Unity UI.
- On starting (`OnStarting`), subscribes to character and local client events.
- On character set (`OnPostSetCharacter`), subscribes to ability controller events for adding abilities.
- On character unset (`OnPreUnsetCharacter`), unsubscribes from events and clears all ability slots.

---

### User Interaction
- **Ability Tabs:** Users can switch between tabs (abilities, known abilities, ability events) using tab buttons.
- **Ability Buttons:** Each ability is represented by a `UIAbilityButton` with icon, tooltip, and click actions.
- **Dynamic Updates:** Abilities are added/removed in real time as the character's abilities change.

---

### Key Methods
- `OnStarting()` / `OnDestroying()`: Manage event subscriptions and cleanup.
- `OnPostSetCharacter()` / `OnPreUnsetCharacter()`: Subscribe/unsubscribe to ability controller events.
- `AddAbility(Ability)` / `AddKnownAbility(BaseAbilityTemplate)` / `AddKnownAbilityEvent(AbilityEvent)`: Add ability buttons to the UI.
- `ClearAllSlots()`: Removes all ability buttons from the UI.
- `Tab_OnClick(int)`: Switches between ability tabs.
- `ShowEntries(List<UIAbilityButton>, bool)`: Shows or hides ability buttons for a given tab.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and icons to match your game's theme.
- **Ability Button Logic:** Extend `UIAbilityButton` to support new interactions or visual effects.
- **Additional Tabs:** Add new ability categories by extending the tab logic.
- **Tooltips:** Enhance tooltips with more detailed information or visuals.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep ability button logic modular for easier maintenance and extension.
- Test with various ability counts and edge cases (no abilities, many abilities, etc.).
- Use tabbed navigation to keep the UI organized and user-friendly.