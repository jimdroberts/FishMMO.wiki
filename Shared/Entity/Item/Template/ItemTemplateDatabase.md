## Description
ScriptableObject database for item templates, providing lookup and storage by name. Used to manage and retrieve item templates for items in the game.

---

## API Access

### Fields
- **private ItemDictionary items**

	*Internal dictionary of item templates, serialized for inspector access.*

### Properties
- **public ItemDictionary Items { get; }**

	*Gets the dictionary of item templates.*

### Methods
- **public BaseItemTemplate GetItem(string name)**

	*Retrieves an item template by name. Returns null if not found.*
	*Parameters:*
		- string name: The name of the item template to retrieve.
	*Returns:*
		- BaseItemTemplate: The item template, or null if not found.*

---

## Basic Usage

### Setup
1. Create a new ItemTemplateDatabase asset via the Unity Editor (Assets > Create > FishMMO > Item > Database).
2. Add BaseItemTemplate assets to the database and assign unique names as keys.
3. Reference the database in scripts or item systems as needed.

### Example
```csharp
// Example 1: Retrieving an item template by name
ItemTemplateDatabase db = ...; // Reference to the database
BaseItemTemplate item = db.GetItem("HealthPotion");
if (item != null) {
    // Use the item template
}

// Example 2: Accessing all items
foreach (var pair in db.Items) {
    string itemName = pair.Key;
    BaseItemTemplate template = pair.Value;
    // Process each item
}
```
---

## Best Practices

- Use unique and descriptive names for each item template key.
- Keep the database asset organized for easy lookup and maintenance.
- Reference the database in item systems to ensure consistent item retrieval.
- Document the purpose of each item in the asset's Inspector description.
