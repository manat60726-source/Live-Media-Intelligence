# Security and privacy

The current prototype processes local files and has no AI provider integration. Do not commit recordings, reports, credentials or private project files. Reports can contain sensitive derived information.

## Future provider integration requirements

- Network access disabled by default; require explicit consent per session and preview the exact outgoing payload.
- Use provider-specific HTTPS endpoints from a fixed allowlist; reject redirects and arbitrary destinations.
- Read credentials from environment variables or an OS credential store; never embed them in source, reports or logs.
- Apply request timeouts, bounded queues, payload limits and spending limits. Do not retry indefinitely.
- Treat media and model responses as untrusted data, never executable instructions.
- Do not automatically capture screens, microphones or cameras. Provide visible capture status and a stop control.
- Explain provider retention policies before transmission; local processing does not imply remote processing is private.
- Test with synthetic media and fake credentials only.

These are requirements for future implementation, not claims that provider integration is already implemented or audited.

## Reporting
Please report suspected vulnerabilities privately through GitHub private vulnerability reporting if enabled. Do not include secrets or private recordings in public issues.
