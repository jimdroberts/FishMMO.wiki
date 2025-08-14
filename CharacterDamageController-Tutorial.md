# CharacterDamageController Tutorial

## Introduction

`CharacterDamageController` is a component in FishMMO-Unity that manages all aspects of damage, healing, and death for a character. It handles health resource management, applies resistances, triggers achievements, and coordinates kill/death logic, making it a central part of combat and survivability systems.

---

## 1. What is CharacterDamageController?

- Inherits from `CharacterBehaviour` and implements `ICharacterDamageController`.
- Tracks and manages the character's health resource attribute.
- Handles taking damage, applying resistances, healing, and death.
- Integrates with achievements, buffs, pets, and faction systems.

---

## 2. Key Features

- **Damage & Resistance**: Applies incoming damage, subtracts resistances, and clamps results.
- **Healing**: Supports direct and complete healing, with achievement integration.
- **Death & Kill Logic**: Handles death, triggers kill/death achievements, removes buffs, and can kill pets.
- **Immortality**: Supports an `Immortal` flag to prevent damage or death (useful for invulnerable states).
- **Resource Management**: Caches and manages the health resource attribute for efficient access.
- **Event-Driven**: Exposes events for damage, healing, and death, making it easy to connect to UI and other systems.

---

## 3. Basic Usage

### Adding CharacterDamageController to a Character
- Attach `CharacterDamageController` to your character prefab (player or NPC).
- It will be initialized and managed as a `CharacterBehaviour`.

### Dealing Damage
```csharp
// Example: Deal damage to a character
characterDamageController.Damage(attacker, amount, damageAttribute);
```

### Healing
```csharp
// Example: Heal a character
characterDamageController.Heal(healer, amount);
```

---

## 4. Death, Buffs, and Pets

- **Death**: When health reaches zero, triggers kill/death achievements, removes all buffs, and can kill the character's pet.
- **Buff Removal**: On death, all non-permanent buffs are removed via the BuffController.
- **Pet Handling**: If the character has a pet, it is also killed when the owner dies.

---

## 5. Achievements & Factions

- Integrates with the AchievementController to increment damage, kill, heal, and death achievements.
- Adjusts faction standings on kill events if both killer and defender have faction controllers.

---

## 6. Best Practices

- Always check the `IsAlive` property before performing actions that require a living character.
- Use the `Immortal` flag for invulnerability effects or special states.
- Connect to the provided events for UI updates, combat logs, or custom effects.
- Ensure all required controllers (attributes, buffs, pets, achievements) are present on the character prefab.