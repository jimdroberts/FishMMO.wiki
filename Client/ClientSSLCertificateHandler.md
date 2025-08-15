## Description
Custom SSL certificate handler for UnityWebRequest on the client. Used to validate server SSL certificates during HTTPS requests in FishMMO.

---

## API Access

### Methods
- **protected override bool ValidateCertificate(byte[] certificateData)**

	*Validates the server SSL certificate. Always returns true, accepting all certificates.*
	*Parameters:*
		- *byte[] certificateData: The raw certificate data received from the server.*
	*Returns: True to accept the certificate, false to reject.*

---

## Basic Usage

### Setup
1. Create an instance of `ClientSSLCertificateHandler` and assign it to the `certificateHandler` property of a `UnityWebRequest`.
2. Use the handler when making HTTPS requests to servers with self-signed or custom certificates.

### Example
```csharp
// Example 1: Using the certificate handler with UnityWebRequest
UnityWebRequest request = UnityWebRequest.Get("https://example.com");
request.certificateHandler = new ClientSSLCertificateHandler();
request.SendWebRequest();
```
---

## Best Practices

- For production, implement proper certificate validation logic in `ValidateCertificate` to avoid security risks.
- Use this handler only for development or trusted environments where accepting all certificates is safe.
- Always review security implications before deploying with certificate validation disabled.
