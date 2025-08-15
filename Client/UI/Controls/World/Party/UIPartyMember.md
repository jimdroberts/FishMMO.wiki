## Description
UI component that represents a single party member row. Displays member name, rank, and health, and provides a dropdown with contextual actions (message, add friend, promote, kick) when clicked.

---

## API Access

### Fields
- **public TMP_Text Name**

	*Text component that displays the party member's character name.*

- **public TMP_Text Rank**

	*Text component used to display the party member's rank. The `GameObject.name` of this field is used to store the enum string for comparisons.*

- **public Slider Health**

	*Slider UI showing the member's current health percentage (0..1).* 

### Methods
- **public void Button_OnClick()**

	*Opens a contextual dropdown for the clicked party member. Resolves the target's character ID, prevents actions on self, and adds buttons for `Message` and `Add Friend`. If the local player's party rank is higher than the target's, it also adds `Promote` and `Kick` actions which broadcast corresponding party messages to the server.*

---

## Basic Usage

### Setup
1. Add `UIPartyMember` to a party member row prefab and expose `Name`, `Rank`, and `Health` in the inspector.
2. Ensure the parent `UIParty` controller manages instantiation and lifecycle of these rows.
3. Confirm `UIDropdown`, `UIChat`, and `ClientNamingSystem` are available at runtime so dropdown actions and name resolution function correctly.

### Example
```csharp
// Created and managed by UIParty
var member = Instantiate(partyMemberPrefab, parent).GetComponent<UIPartyMember>();
member.Name.text = "PlayerOne";
member.Rank.text = PartyRank.Member.ToString();
member.Health.value = 0.75f;

// Clicking the row will show the dropdown with actions (Message, Add Friend, Promote/Kick if allowed).
```

---

## Best Practices

- Use the `GameObject.name` of the `Rank` text to store the string enum value (the class reads it via `Enum.TryParse`) — keep it consistent.
- Keep dropdown callbacks lightweight; they run on user interaction and may perform async name resolution.
- Ensure server-side validation for promote/kick operations; client only requests actions via broadcasts.
- Localize UI strings for multi-language support (button labels, chat messages).
- Avoid heavy work inside `ClientNamingSystem` callbacks; update only necessary UI fields.
