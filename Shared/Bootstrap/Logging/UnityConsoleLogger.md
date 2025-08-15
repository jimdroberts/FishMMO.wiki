## Description
Implements `ILogger` to output log entries to the Unity Editor console. Supports Unity rich text coloring, log level filtering, and structured log formatting for enhanced debugging and development in FishMMO projects.

---

## API Access

### Fields
- **private readonly UnityConsoleLoggerConfig config**

	*The configuration for this Unity console logger instance.*

- **private HashSet<LogLevel> allowedLevels**

	*The set of log levels this logger is allowed to process.*

- **private Dictionary<LogLevel, string> logLevelColors**

	*Configured colors for each log level.*

- **private readonly Action<string> internalLogCallback**

	*Internal logging callback for messages specific to the UnityConsoleLogger's operation.*

### Properties
- **public bool IsEnabled { get; private set; }**

	*Indicates whether this logger is enabled.*

- **public IReadOnlyCollection<LogLevel> AllowedLevels**

	*The set of allowed log levels (read-only).* 

- **public bool HandlesConsoleParts**

	*Indicates if this logger handles console parts directly (always false).* 

### Methods
- **public UnityConsoleLogger(UnityConsoleLoggerConfig config, Action<string> internalLogCallback = null)**

	*Initializes a new instance of the UnityConsoleLogger.*
	*config: UnityConsoleLoggerConfig - Configuration for the Unity console logger.*
	*internalLogCallback: Action<string> - Optional: A callback action for internal messages from the logger itself. If null, defaults to System.Console.WriteLine.*

- **public async Task Log(LogEntry entry)**

	*Logs a structured entry to the Unity console, formatted similarly to ConsoleFormatter.*
	*entry: LogEntry - The log entry to send.*
	*Returns: Task representing the async log operation.*

- **public void SetEnabled(bool enabled)**

	*Sets the enabled state of the logger.*
	*enabled: bool - True to enable, false to disable.*

- **public void SetAllowedLevels(HashSet<LogLevel> levels)**

	*Sets the specific log levels that this logger is allowed to process. Replaces any previously configured allowed levels.*
	*levels: HashSet<LogLevel> - The LogLevels to allow. If null or empty, no levels will be allowed.*

- **public void Dispose()**

	*Disposes the UnityConsoleLogger. No unmanaged resources to dispose for a simple console logger.*

---

## Basic Usage

### Setup
1. Instantiate `UnityConsoleLogger` with a configuration object and optional internal log callback.
2. Use `SetAllowedLevels` to control which log levels are processed by this logger.
3. Use `SetEnabled` to enable or disable logging output as needed.
4. Call `Log` to output structured log entries to the Unity console.
5. Dispose the logger when no longer needed.

### Example
```csharp
// Example 1: Creating and using UnityConsoleLogger
var config = new UnityConsoleLoggerConfig
{
    AllowedLevels = new HashSet<LogLevel> { LogLevel.Info, LogLevel.Warning, LogLevel.Error },
    Enabled = true,
    LogLevelColors = new Dictionary<LogLevel, string>
    {
        { LogLevel.Info, "white" },
        { LogLevel.Warning, "yellow" },
        { LogLevel.Error, "red" }
    }
};
var logger = new UnityConsoleLogger(config);
await logger.Log(new LogEntry { Level = LogLevel.Info, Source = "System", Message = "Server started." });

// Example 2: Changing allowed log levels
logger.SetAllowedLevels(new HashSet<LogLevel> { LogLevel.Error });

// Example 3: Disabling the logger
logger.SetEnabled(false);
```
---

## Best Practices

- Use log level filtering to control verbosity and focus on relevant log messages.
- Configure log level colors for clear visual distinction in the Unity console.
- Always dispose the logger when finished to ensure clean resource management.
- Integrate with FishMMO logging infrastructure for unified log output and error handling.
- Use the internal log callback for logger-specific diagnostics and troubleshooting.
