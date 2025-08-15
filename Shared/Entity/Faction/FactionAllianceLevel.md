## Description
Defines the alliance level between two factions (e.g., Ally, Neutral, Enemy). Used in faction matrices to determine relationships and interactions.

---

## Basic Usage

### Setup
1. Use the FactionAllianceLevel enum to represent the relationship between two factions in your systems.
2. Assign values such as Ally, Neutral, or Enemy to indicate the type of relationship.

### Example
```csharp
// Example 1: Assigning an alliance level
FactionAllianceLevel relationship = FactionAllianceLevel.Ally;

// Example 2: Using in a matrix
matrix.Factions[x + y * count] = FactionAllianceLevel.Enemy;
```
---

## Best Practices

- Use FactionAllianceLevel to clearly define and check relationships between factions.
- Prefer using the enum values (Ally, Neutral, Enemy) for clarity and maintainability.
- Store alliance levels in matrices or data structures for efficient lookups.
