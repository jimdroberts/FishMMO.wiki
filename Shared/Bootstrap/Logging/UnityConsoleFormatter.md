## Description
Implements `IConsoleFormatter` to output log entries to the Unity Editor console. Supports Unity rich text coloring, structured log formatting, and colored part output for enhanced log readability in FishMMO development and debugging workflows.

---

## API Access

### Fields
- **private Dictionary<LogLevel, string> logLevelColors**

	*Configured colors for each log level.*

- **private bool _includeTimestamps**

	*Controls whether timestamps are included in formatted output.*

### Methods
- **public UnityConsoleFormatter(Dictionary<LogLevel, string> logLevelColors, bool includeTimestamps)**

	*Initializes a new instance of the UnityConsoleFormatter with specified log level colors.*
	*logLevelColors: Dictionary<LogLevel, string> - A dictionary mapping LogLevels to Unity rich text color strings.*
	*includeTimestamps: bool - If true, timestamps will be included in the formatted output.*

- **public void WriteStructuredLog(LogEntry entry)**

	*Formats and writes a structured log entry to the Unity console, mimicking the columnar layout of ConsoleFormatter.*
	*entry: LogEntry - The log entry to format and write.*

- **public void WriteColoredParts(LogLevel level, string source, int columnWidth = 0, params (string color, string text)[] parts)**

	*Writes a message to the Unity console composed of multiple colored parts. Implements IConsoleFormatter.WriteColoredParts.*
	*level: LogLevel - The log level for this message (used for a prefix, not for direct coloring of parts).* 
	*source: string - The source of the log message.*
	*columnWidth: int - Optional. The minimum width for each text segment. Text will be padded if shorter. Use 0 or negative for no padding.*
	*parts: (string color, string text)[] - An array of tuples, where each tuple contains a color (hex or named) and the text for that part.*

---

## Basic Usage

### Setup
1. Instantiate `UnityConsoleFormatter` with a log level color mapping and timestamp preference.
2. Use `WriteStructuredLog` to output structured log entries to the Unity console.
3. Use `WriteColoredParts` to output custom colored log messages for advanced formatting needs.
4. Integrate with FishMMO logging infrastructure for consistent log output.

### Example
```csharp
// Example 1: Creating and using UnityConsoleFormatter
var logLevelColors = new Dictionary<LogLevel, string>
{
    { LogLevel.Info, "white" },
    { LogLevel.Warning, "yellow" },
    { LogLevel.Error, "red" }
};
var formatter = new UnityConsoleFormatter(logLevelColors, true);
formatter.WriteStructuredLog(new LogEntry { Level = LogLevel.Info, Source = "System", Message = "Server started." });

// Example 2: Writing colored parts
formatter.WriteColoredParts(LogLevel.Info, "System", 0, ("green", "[OK]"), ("white", " Server initialized."));
```
---

## Best Practices

- Use structured log formatting for consistent and readable output in the Unity console.
- Configure log level colors to visually distinguish log severity.
- Include timestamps for easier debugging and log correlation.
- Use `WriteColoredParts` for advanced log scenarios requiring custom colorization or formatting.
- Integrate with FishMMO logging and error handling systems for unified log management.
