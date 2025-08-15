## Description
Controls the activation, management, and synchronization of abilities for a character, including known abilities, events, and network state. Handles ability casting, queuing, cooldowns, and client/server synchronization in the FishMMO system.

---

## API Access

### Fields
- **private static System.Random playerSeedGenerator**

	*Static RNG for generating player ability seeds (server-side).*

- **public const long NO_ABILITY**

	*Constant representing no active ability.*

- **private long currentAbilityID**

	*The ID of the currently activating ability, or NO_ABILITY if none.*

- **private bool interruptQueued**

	*True if an interrupt is queued for the current ability.*

- **private long queuedAbilityID**

	*The ID of the next ability to activate after the current one, or NO_ABILITY if none.*

- **private float remainingTime**

	*Remaining time for the current ability activation or cooldown.*

- **private KeyCode heldKey**

	*The key currently held for ability activation.*

- **private System.Random abilitySeedGenerator**

	*RNG for ability-specific randomization (server-side).*

- **private int abilitySeed**

	*The seed used to initialize the ability RNG.*

- **private int currentSeed**

	*The current seed value for ability RNG.*

- **public Transform AbilitySpawner**

	*Transform used as the spawn point for ability objects (e.g., projectiles).*

- **public CharacterAttributeTemplate AttackSpeedReductionTemplate**

	*Attribute template for attack speed reduction (physical abilities).*

- **public CharacterAttributeTemplate CastSpeedReductionTemplate**

	*Attribute template for cast speed reduction (magical abilities).*

- **public CharacterAttributeTemplate CooldownReductionTemplate**

	*Attribute template for cooldown reduction.*

- **public AbilityEvent BloodResourceConversionTemplate**

	*Ability event template for converting blood resource (e.g., health for mana).*

- **public AbilityEvent ChargedTemplate**

	*Ability event template for charged abilities.*

- **public AbilityEvent ChanneledTemplate**

	*Ability event template for channeled abilities.*

### Events
- **public event Func<bool> OnCanManipulate**

	*Event invoked to check if the character can manipulate abilities (e.g., not stunned).*

- **public event Action<string, float, float> OnUpdate**

	*Event for ability UI updates (e.g., cast bar, telegraphs).*

- **public event Action OnInterrupt**

	*Event invoked when the current ability is interrupted.*

- **public event Action OnCancel**

	*Event invoked when the current ability is cancelled.*

- **public event Action OnReset**

	*Event invoked to reset the ability UI.*

- **public event Action<Ability> OnAddAbility**

	*Event invoked when a new ability is added to the character.*

- **public event Action<BaseAbilityTemplate> OnAddKnownAbility**

	*Event invoked when a new base ability is learned.*

- **public event Action<AbilityEvent> OnAddKnownAbilityEvent**

	*Event invoked when a new ability event is learned.*

### Properties
- **public Dictionary<long, Ability> KnownAbilities { get; private set; }**

	*All known abilities for this character, indexed by ability ID.*

- **public HashSet<int> KnownBaseAbilities { get; private set; }**

	*All known base ability template IDs for this character.*

- **public HashSet<int> KnownAbilityEvents { get; private set; }**

	*All known ability event template IDs for this character.*

- **public HashSet<int> KnownAbilityOnTickEvents { get; private set; }**

	*All known OnTick event template IDs for this character.*

- **public HashSet<int> KnownAbilityOnHitEvents { get; private set; }**

	*All known OnHit event template IDs for this character.*

- **public HashSet<int> KnownAbilityOnPreSpawnEvents { get; private set; }**

	*All known OnPreSpawn event template IDs for this character.*

- **public HashSet<int> KnownAbilityOnSpawnEvents { get; private set; }**

	*All known OnSpawn event template IDs for this character.*

- **public HashSet<int> KnownAbilityOnDestroyEvents { get; private set; }**

	*All known OnDestroy event template IDs for this character.*

- **public bool IsActivating**

	*True if an ability is currently being activated.*

- **public bool AbilityQueued**

	*True if an ability is queued to activate after the current one.*

### Methods
- **public override void OnAwake()**

	*Initializes ability controller state and RNG on awake.*

- **public override void OnStartNetwork()**

	*Registers for network tick events and initializes network state.*

- **public override void OnStopNetwork()**

	*Unregisters from network tick events and cleans up network state.*

- **public override void ResetState(bool asServer)**

	*Resets the ability controller state, clearing all known abilities and events.*
    *Parameters:*
    - *bool asServer: Whether the reset is occurring on the server.*

- **public override void OnStartCharacter()**

	*Initializes client-side state and registers for client broadcasts.*

- **public override void OnStopCharacter()**

	*Cleans up client-side state and unregisters from client broadcasts.*

// ...existing code...

---

## Basic Usage

### Setup
1. Attach `AbilityController` to a character to manage their abilities.
2. Configure ability templates, event templates, and attribute templates as needed in the Inspector or via script.
3. Integrate with the character, network, and UI systems to handle ability activation, queuing, and synchronization.
4. Use the provided events and methods to update UI, handle ability logic, and respond to network state changes.

### Example
```csharp
// Example 1: Using AbilityController to Manage Character Abilities

// This example demonstrates how to use AbilityController to manage abilities
// for a character, including adding abilities and responding to events.

public class MyCharacter : MonoBehaviour
{
    public AbilityController abilityController;

    void Start()
    {
        abilityController.OnAddAbility += OnAbilityAdded;
    }

    void OnAbilityAdded(Ability ability)
    {
        // Handle new ability (e.g., update UI)
    }
}
```
