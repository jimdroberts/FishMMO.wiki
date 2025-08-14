# UICharacterCreate Tutorial

## Introduction

`UICharacterCreate` is a Unity UI component responsible for handling the character creation process in the FishMMO-Unity client. It manages the user interface for selecting a character's name, race, model, and spawn location, and coordinates the creation request with the server. This tutorial explains its features, usage, and best practices for extending or customizing the character creation workflow.

---

## Features

- Dropdowns for selecting race, model, and spawn location
- Input field for character name
- Dynamic population of options based on available templates and allowed spawn points
- Validation of character name and selection
- Handles networked character creation requests and responses
- UI feedback for creation results and errors
- Integration with other UI panels (e.g., character select, login)

## Usage

### Initialization
- The component is typically attached to a character creation panel in the Unity UI.
- On client set (`OnClientSet`), it initializes dropdowns for race and model, populates spawn locations, and subscribes to network events.
- On client unset (`OnClientUnset`), it unsubscribes from events to prevent memory leaks.

---

### User Interaction
- **Name Input:** The user enters a character name, which is validated for allowed characters and length.
- **Race Dropdown:** Selecting a race updates the available models and spawn locations.
- **Model Dropdown:** Selecting a model updates the preview (if implemented).
- **Spawn Location Dropdown:** Only locations allowed for the selected race are shown.
- **Create Button:** Validates all selections and sends a creation request to the server.
- **Result Feedback:** Displays success or error messages based on the server response.
- **Quit Buttons:** Allow returning to login or quitting the application.

---

### Key Methods
- `OnClientSet()`: Initializes UI and event subscriptions.
- `OnClientUnset()`: Cleans up event subscriptions.
- `OnCharacterNameChangeEndEdit(TMP_InputField)`: Updates the character name.
- `OnRaceDropdownValueChanged(TMP_Dropdown)`: Updates race and resets model selection.
- `OnModelDropdownValueChanged(TMP_Dropdown)`: Updates model selection and preview.
- `OnSpawnLocationDropdownValueChanged(TMP_Dropdown)`: Updates selected spawn position.
- `OnClick_CreateCharacter()`: Validates input and sends creation request.
- `OnClientCharacterCreateResultBroadcastReceived(...)`: Handles server response.
- `SetCreateButtonLocked(bool)`: Enables/disables the create button to prevent duplicate requests.

---

## Customization & Extension

- **Adding New Races/Models:** Update the `RaceTemplate` assets and ensure they are registered in the cache. The UI will automatically populate new options.
- **Custom Validation:** Extend the validation logic in `OnClick_CreateCharacter()` for additional rules (e.g., profanity filter, reserved names).
- **Model Preview:** Implement the `UpdateModel()` method to show a 3D preview of the selected model.
- **UI Styling:** Customize the Unity UI components (dropdowns, buttons, input fields) for your game's theme.
- **Additional Fields:** Add new UI elements (e.g., class selection, appearance customization) and update the logic to handle them.

---

## Best Practices

- Always unsubscribe from events in `OnClientUnset` to avoid memory leaks.
- Use the provided validation methods to ensure only valid data is sent to the server.
- Keep UI feedback clear and informative for a better user experience.
- When extending, keep logic modular and avoid hardcoding template data in the UI script.
- Test character creation with various edge cases (invalid names, unavailable spawn points, etc.).