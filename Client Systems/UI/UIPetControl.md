# UIPetControl Tutorial

## Introduction

`UIPetControl` is a Unity UI component that manages the player's pet interface in the FishMMO-Unity client. It displays pet information, health, and provides UI for pet commands such as follow, stay, summon, and release. This tutorial explains its features, usage, extension points, and best practices for customizing the pet control UI.

---

## Features

- Displays pet name and health bar
- Integrates with the character's pet controller for real-time updates
- Provides UI for pet commands: follow, stay, summon, and release
- Handles pet summoned and destroyed events
- Automatically updates and hides UI as needed
- Cleans up UI and unsubscribes from events on character change or logout

## Usage

### Initialization
- Attach `UIPetControl` to your pet control panel in the Unity UI.
- On character set (`OnPostSetCharacter`), subscribes to pet controller events and updates pet UI.
- On character unset (`OnPreUnsetCharacter`), unsubscribes from pet controller events and resets pet UI.

---

### User Interaction
- **Pet Display:** Shows the pet's name and health bar when a pet is summoned.
- **Pet Commands:** Use UI buttons to send follow, stay, summon, or release commands to the pet.
- **Dynamic Updates:** UI updates in real time as the pet is summoned, destroyed, or its health changes.

---

### Key Methods
- `OnPostSetCharacter()` / `OnPreUnsetCharacter()`: Subscribe/unsubscribe to pet controller events and update UI.
- `PetController_OnPetSummoned(Pet)`: Updates UI when a pet is summoned.
- `PetController_OnPetDestroyed()`: Hides UI when a pet is destroyed.
- `OnFollowPet()` / `OnStayPet()` / `OnSummonPet()` / `OnReleasePet()`: Send commands to the pet.

---

## Customization & Extension

- **UI Styling:** Customize the layout, button prefabs, and health bar to match your game's theme.
- **Pet Logic:** Extend pet commands or add new interactions as needed.
- **Additional Features:** Add pet experience, skills, or other stats to the UI.

---

## Best Practices

- Always unsubscribe from events and clear UI on character change or logout.
- Keep pet control UI logic modular for easier maintenance and extension.
- Test with various pet types and edge cases (no pet, pet destroyed, etc.).