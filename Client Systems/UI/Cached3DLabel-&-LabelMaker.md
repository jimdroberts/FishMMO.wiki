## Description
Represents a single pooled 3D world-space label using TextMeshPro. Cached3DLabel is a small, self-contained component responsible for displaying text in world space (for example: floating damage numbers, names, or notifications). Labels can be cached and reused by the `LabelMaker` pool for performance.

Located in: `Assets/Scripts/Client/UI/3DLabelMaker/Cached3DLabel.cs` (namespace `FishMMO.Client`). Implements `IReference`.

---

## API Access

### Fields
- **private bool manualCache**

	*When true the label must be returned to the pool manually; otherwise the label will be automatically cached when its remaining time expires.*

- **private float remainingTime**

	*Remaining time (in seconds) before the label is automatically cached when not in manual cache mode.*

- **public TextMeshPro TMP**

	*Reference to the TextMeshPro component used to render the label text. Must be set on the prefab or assigned at runtime.*

### Methods
- **void Update()**

	*Unity Update loop. Decrements `remainingTime` when not in manual-cache mode and calls `LabelMaker.Cache(this)` when time runs out.*

- **void Initialize(string text, Vector3 position, Color color, float fontSize, float persistTime, bool manualCache)**

	*Initializes the label text, color, font size, world position (adjusted by the text bounds height), persistence time, and caching mode. Activates the GameObject.*

- **void SetPosition(Vector3 position)**

	*Sets the world position of the label's transform.*

- **void SetText(string text)**

	*Updates the `TMP.text` if `TMP` is assigned.*

---

## Basic Usage

### Setup
1. Create or use the provided label prefab that contains a `Cached3DLabel` component and a `TextMeshPro` (assigned to the `TMP` field).
2. Prefer using `LabelMaker` to display and manage label pooling (it dequeues, initializes and caches labels for you).
3. If using the component directly, instantiate the prefab and call `Initialize(...)` with the desired parameters.

### Example
```csharp
// Preferred: use LabelMaker which handles pooling for you
Cached3DLabel label = LabelMaker.Display3D("+100", worldPosition, Color.yellow, 2f, 1.0f, false);

// Direct usage (manual lifecycle)
var go = Instantiate(labelPrefab3D); // prefab with Cached3DLabel + TMP
var labelComp = go.GetComponent<Cached3DLabel>();
labelComp.Initialize("Hello", worldPosition, Color.white, 1.5f, 0.75f, false);

// To keep a label persistent (manually cached):
labelComp.Initialize("Persistent", worldPosition, Color.white, 2f, 0f, true);
// later when done: LabelMaker.Cache(labelComp);
```

---

## Best Practices

- Use `LabelMaker.Display3D(...)` whenever possible to benefit from pooling and avoid runtime allocations.
- Ensure the `TMP` field is assigned on the prefab to avoid null checks at runtime.
- Use `manualCache = true` only for persistent labels you plan to keep and return explicitly with `LabelMaker.Cache(...)`.
- Keep `persistTime` reasonably small for transient effects (damage numbers, status messages) to limit active object counts.
- If moving the label each frame, call `SetPosition(...)` instead of repeatedly re-initializing.

