# Security and privacy

**Open for:** access controls, credentials, dependency trust, or handling sensitive data.

**Know first:** [Authorization](../topics/security-and-privacy.md#authorization) · [Data minimization](../topics/security-and-privacy.md#data-minimization) · [Secrets](../topics/security-and-privacy.md#secrets).

**Agent:** Identify the assets and trust boundaries. Use maintained platform controls and libraries; avoid custom authentication or cryptography. Verify allowed and denied cases with synthetic data in an authorized environment.

## Requirements and design

| Open | Reach for it when |
| --- | --- |
| [OWASP ASVS](https://asvs.owasp.org/) | Selecting traceable application security requirements by version and scope. |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Looking up defensive practices for a specific implementation decision. |
| [NIST SSDF](https://csrc.nist.gov/projects/ssdf) | Designing a secure development process and supplier expectations. |
| [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/) | Evaluating assurance, authentication, or federation needs. |
| [OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html) | Reviewing OAuth flows and current defensive recommendations. |
| [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) | Checking the identity layer, claims, and validation requirements. |
| [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/) | Understanding the browser public-key credential contract; check spec status and support. |
| [NIST Privacy Framework](https://www.nist.gov/privacy-framework) | Mapping privacy risk across data processing and retention. |

## Defensive tooling

| Open | Reach for it when |
| --- | --- |
| [OSV-Scanner](https://google.github.io/osv-scanner/) | Checking resolved dependencies for known advisories; absence of findings isn't proof of safety. |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Scanning your repository for accidental credential exposure; rotate confirmed exposures. |
| [Sigstore Cosign](https://docs.sigstore.dev/cosign/) | Verifying artifact signatures and the expected signer identity. |
| [SLSA](https://slsa.dev/) | Evaluating provenance and build supply-chain controls. |
