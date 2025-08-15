## Description
Custom Unity Editor for FactionMatrixTemplate. Provides a matrix UI for editing faction relationships. Automatically mirrors alliance levels and allows rebuilding matrix/factions from the inspector.

---

## API Access

### Methods
- **public override void OnInspectorGUI()**

	*Draws the custom inspector GUI for editing the faction matrix. Handles matrix layout, mirroring, and rebuild buttons.*

---

## Basic Usage

### Setup
1. Ensure you have a FactionMatrixTemplate asset in your project.
2. Attach the FactionMatrixTemplate to a ScriptableObject and select it in the Inspector.
3. The custom editor will display a matrix for editing faction relationships.
4. Use the "Rebuild Matrix" and "Rebuild Factions" buttons to refresh the matrix or faction list as needed.

### Example
```csharp
// Example 1: Editing Faction Relationships in the Inspector
// 1. Select a FactionMatrixTemplate asset in the Unity Inspector.
// 2. Use the matrix UI to set alliance levels between factions.
// 3. Click "Rebuild Matrix" to reset relationships, or "Rebuild Factions" to refresh the faction list.
// 4. Changes are automatically mirrored and saved.

// Example 2: Creating a New FactionMatrixTemplate
// 1. Create a new ScriptableObject of type FactionMatrixTemplate.
// 2. Assign factions to the template.
// 3. Use the custom editor to configure relationships.
```
---

## Best Practices

- Always use the provided buttons to rebuild the matrix or factions to ensure data consistency.
- Double-check that all factions are assigned before editing relationships.
- The diagonal of the matrix is always set to "Ally" for self-relations and cannot be changed.
- Mirrored values ensure symmetry; editing one side of the matrix updates the other automatically.
