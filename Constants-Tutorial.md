# Constants Tutorial

## Introduction

The `Constants` class in FishMMO-Unity is a static utility class that centralizes important configuration values, validation rules, and utility methods used throughout the project. This tutorial will help you understand its structure, how to use it, and how to extend it for your own needs.

---

## 1. What is the Constants Class?

`Constants` is a static class containing:
- Project-wide configuration values (e.g., directory names, file paths, project names)
- Validation methods for addresses, usernames, passwords, and more
- Layer and authentication settings
- Character movement and physics constants
- Utility methods for working directories and temporary paths

---

## 2. When Should You Use It?

- When you need to reference a shared value (like a directory name or max username length) in multiple scripts
- When you want to validate user input (IP addresses, usernames, passwords, etc.)
- When you need to access project-specific paths or settings in a platform-agnostic way
- When you want to keep your code DRY and avoid magic numbers or strings

---

## 3. Basic Usage

### Accessing Constants

All members are static, so you can access them directly:

```csharp
string tempPath = Constants.GetTemporaryPath();
int maxHotkeys = Constants.Configuration.MaximumPlayerHotkeys;
float runSpeed = Constants.Character.RunSpeed;
```

### Validating Input

```csharp
if (!Constants.Authentication.IsAllowedUsername(username))
{
    Debug.LogError("Invalid username!");
}

if (!Constants.IsAddressValid(ipAddress))
{
    Debug.LogError("Invalid IP address!");
}
```

---

## 4. Structure Overview

- **TemplateTypeCache**: List of template type names used for caching and reflection.
- **IsAddressValid**: Validates IP addresses and hostnames.
- **GetWorkingDirectory / GetTemporaryPath**: Returns platform-appropriate paths for working and temp directories.
- **Configuration**: Project and file path constants.
- **Layers**: LayerMask values for Unity physics and rendering layers.
- **Authentication**: Validation rules and methods for account, character, and guild names.
- **Character**: Movement speeds, stamina costs, and gravity vector.

---

## 5. Extending Constants

To add your own constants or validation methods, simply add new static fields or methods to the appropriate nested class, or create a new nested class for your feature area.

Example:
```csharp
public static class MyFeature
{
    public const int MaxWidgets = 10;
    public static bool IsWidgetNameValid(string name) => ...;
}
```

---

## 6. Best Practices

- Use `Constants` for any value or rule that is referenced in more than one place.
- Avoid hardcoding strings, numbers, or regex patterns in your business logic—put them in `Constants` instead.
- Group related constants in nested static classes for clarity.
- Use the provided validation methods to keep input checks consistent across your project.

---

## Conclusion

The `Constants` class is a central place for all your project’s shared values and validation logic. Using it will make your codebase more maintainable, consistent, and easy to update as your project grows.
