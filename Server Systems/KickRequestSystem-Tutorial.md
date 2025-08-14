# KickRequestSystem Tutorial

## Introduction

The `KickRequestSystem` is a server-side component in FishMMO-Unity responsible for processing kick requests from the database and disconnecting player accounts as needed. It periodically polls the database for new kick requests, sets affected accounts offline, and ensures that connections are properly terminated across the server cluster.

---

## Features

- **Database-Driven Kicking:** Polls the database for new kick requests and processes them in real time.
- **Connection Management:** Kicks active connections for accounts with pending kick requests.
- **Account State Update:** Sets all characters for a kicked account to offline in the database.
- **Incremental Polling:** Tracks the last processed request and fetches only new kick requests each cycle.
- **Event-Driven Cleanup:** Removes kick requests for accounts that disconnect.

## Usage

### Initialization
- Call `InitializeOnce()` to:
  - Subscribe to server connection state events for handling connection and disconnection.
  - Prepare the system for periodic polling and processing.

---

### Polling and Processing
- The `LateUpdate()` method:
  - Periodically polls the database for new kick requests at the interval specified by `UpdatePumpRate` (default: 5 seconds).
  - Fetches up to `UpdateFetchCount` requests per poll.
  - Calls `ProcessKickRequests()` to handle each request.

---

### Kick Request Handling
- For each kick request:
  - Sets all characters for the account offline in the database.
  - Checks if the account has logged in after the kick request was created; if so, skips kicking.
  - If the account is currently connected, kicks the connection with an appropriate reason.
- When a connection disconnects, any pending kick requests for that account are deleted from the database.

---

## Customization & Extension

- **Polling Rate:** Adjust `UpdatePumpRate` to control how often the system checks for new kick requests.
- **Batch Size:** Change `UpdateFetchCount` to increase or decrease the number of requests processed per poll.
- **Event Hooks:** Extend or override event handlers for custom logic on connection state changes or kick processing.
- **Database Integration:** Integrate with custom kick request logic by modifying service calls.

---

## Best Practices

- Ensure the database context is valid before performing operations.
- Monitor logs for issues with kick request processing or connection management.
- Clean up all event subscriptions in `Destroying()` to prevent memory leaks.
- Use incremental polling to avoid reprocessing old requests and to scale efficiently.