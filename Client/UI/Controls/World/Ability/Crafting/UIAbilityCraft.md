## Description
A UI control for crafting abilities in the FishMMO client. Allows players to select a base ability, add event slots, and craft new abilities using in-game currency. Integrates with the network system to broadcast crafting actions to the server and updates the UI to reflect ability descriptions and costs.

---

## API Access

### Fields
- **public UITooltipButton MainEntry**

	*The main entry button for the ability to craft.*

- **public TMP_Text AbilityDescription**

	*The text field displaying the ability description.*

- **public TMP_Text CraftCost**

	*The text field displaying the crafting cost.*

- **public RectTransform AbilityEventParent**

	*The parent RectTransform for ability event buttons.*

- **public UITooltipButton AbilityEventPrefab**

	*The prefab used to instantiate ability event buttons.*

- **public CharacterAttributeTemplate CurrencyTemplate**

	*The template for the currency used to craft abilities.*

### Methods
- **public override void OnClientSet()**

	*Registers the broadcast handler for ability crafting.*

- **public override void OnClientUnset()**

	*Unregisters the broadcast handler for ability crafting.*

- **public override void OnStarting()**

	*Subscribes to main entry button events.*

- **public override void OnDestroying()**

	*Unsubscribes from main entry button events and clears event slots.*

- **private void OnClientAbilityCrafterBroadcastReceived(AbilityCrafterBroadcast msg, Channel channel)**

	*Handles the broadcast message for ability crafting. Updates the interactable ID and shows the UI.*

- **private void MainEntry_OnLeftClick(int index, object[] optionalParams)**

	*Opens the selector for base abilities and updates the main entry and event slots.*

- **private void MainEntry_OnRightClick(int index, object[] optionalParams)**

	*Clears the main entry and event slots.*

- **private void EventEntry_OnLeftClick(int index, object[] optionalParams)**

	*Opens the selector for ability events and updates the event slot.*

- **private void EventEntry_OnRightClick(int index, object[] optionalParams)**

	*Clears the event slot.*

- **private void UpdateMainDescription()**

	*Updates the main ability description and crafting cost display.*

- **private void ClearSlots()**

	*Clears all event slots from the UI.*

- **private void SetEventSlots(int count)**

	*Sets up the specified number of event slots for ability crafting.*

- **public void OnCraft()**

	*Handles the crafting action, validates currency, and broadcasts the craft event to the server.*

---

## Basic Usage

### Setup
1. Attach `UIAbilityCraft` to a crafting UI GameObject in the Unity Editor.
2. Assign all required UI fields in the Inspector: `MainEntry`, `AbilityDescription`, `CraftCost`, `AbilityEventParent`, `AbilityEventPrefab`, and `CurrencyTemplate`.
3. Ensure the network and configuration systems are available and properly set up.

### Example
```csharp
// Example usage in a MonoBehaviour
public UIAbilityCraft abilityCraft;

void Start() {
    abilityCraft.OnStarting();
}

// To craft an ability
abilityCraft.OnCraft();
```

---

## Best Practices

- Always assign all UI references in the Inspector to avoid null reference errors.
- Use event subscriptions in `OnStarting`/`OnDestroying` to avoid memory leaks.
- Validate currency and ability selections before crafting.
- Keep the UI updated by calling `UpdateMainDescription()` after changes.
- Integrate with the network system for multiplayer crafting actions.
