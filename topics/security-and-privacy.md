# Security and privacy

[Topic index](../README.md#find-a-concept)

## Authorization

Authentication establishes identity. Authorization decides whether that identity can perform this action on this resource. Hiding a button is not enforcement.

**Agent:** Enforce the access decision where the resource is read or changed. In an authorized test environment, exercise an allowed role, a denied role, and a different owner or tenant when applicable. Check both the response and whether any data actually changed or leaked.

- **Guide** — [OWASP: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): deny by default and validate permissions on each request; derive roles and ownership rules from the application.

## Data minimization

Data minimization means collecting and retaining only what is needed for a defined purpose. Debug output, screenshots, analytics, and prompts can become unintended copies.

**Agent:** Trace one sensitive field from collection to storage, logs, and external services. Remove unneeded copies or redact at the boundary. With synthetic data, verify the field is absent from outputs where it isn't needed.

- **Guide** — [W3C Privacy Principles](https://www.w3.org/TR/privacy-principles/): principles for exposing and retaining less data; not a substitute for jurisdiction-specific legal advice.

## Secrets

A secret grants access. Moving it out of the source file doesn't protect it if it appears in logs, generated assets, or repository history.

**Agent:** Use the approved secret store or injection mechanism. Check diffs and built artifacts for accidental exposure without printing secret values. If a real credential was exposed, report it privately and arrange revocation or rotation; removing a line alone isn't remediation.

- **Guide** — [OWASP: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html): storage, rotation, and lifecycle; use platform-specific controls and incident procedures.
