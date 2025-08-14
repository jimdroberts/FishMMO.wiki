# UICharacterControl Tutorial

## Introduction

`UICharacterControl` is a foundational Unity UI component in FishMMO-Unity that manages the association between UI elements and the player character. It provides a standardized way for UI controls to respond to character changes, ensuring that UI elements update, subscribe, or clean up as the character context changes. This tutorial explains its features, usage, extension points, and best practices for integrating and extending character-aware UI controls.

---

## Features

- Manages the current player character reference for UI controls
- Provides events and virtual methods for character set/unset lifecycle
- Ensures proper initialization and cleanup when the character changes
- Supports pre/post set and unset hooks for custom logic
- Inherits from `UIControl` for consistent UI management

## Usage

### Initialization
- Inherit from `UICharacterControl` for any UI element that needs to track or interact with the player character (e.g., health bars, inventory, target UI).
- Use `SetCharacter(IPlayerCharacter)` to associate the control with a character.
- Use `UnsetCharacter()` to disassociate and clean up.

---

### Character Lifecycle
- **OnPreSetCharacter:** Override to add logic before the character is set (e.g., unsubscribe from old events).
- **OnPostSetCharacter:** Override to add logic after the character is set (e.g., subscribe to new events, update UI).
- **OnPreUnsetCharacter:** Override to add logic before the character is unset (e.g., cleanup, save state).
- **OnPostUnsetCharacter:** Override to add logic after the character is unset (e.g., reset UI, null references).
- **OnSetCharacter / OnUnsetCharacter:** Subscribe to these events for additional custom behavior.

---

### Key Methods
- `SetCharacter(IPlayerCharacter)`: Sets the character, invoking pre/post set hooks and events.
- `UnsetCharacter()`: Unsets the character, invoking pre/post unset hooks and events.
- `OnStarting()` / `OnDestroying()`: Initialization and cleanup for the UI control itself.

---

## Customization & Extension

- **Subclassing:** Inherit and override virtual methods to implement custom UI logic tied to the character lifecycle.
- **Event Handling:** Use the provided events to decouple UI logic from the control's implementation.
- **Multiple Controls:** Use in any UI element that needs to update when the player character changes.

---

## Best Practices

- Always clean up event subscriptions and references in unset hooks to prevent memory leaks.
- Use pre/post hooks to separate setup and teardown logic for clarity and maintainability.
- Test UI controls with character switching and edge cases (null, destroyed, or invalid characters).