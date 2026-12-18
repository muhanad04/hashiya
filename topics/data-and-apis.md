# Data and APIs

[Topic index](../README.md#find-a-concept)

## Idempotency and retries

An operation is idempotent when repeating the same request has the same intended effect as making it once. The response may differ. For example, after a successful deletion, repeating the request might return “not found” without changing anything else.

**Agent:** Before adding retries, check the actual endpoint contract. For a write with an idempotency key, confirm when to reuse the key and what happens if the payload changes or the key expires. Simulate a lost response after a successful write in a test environment and verify that retrying causes only one intended effect.

- **Standard** — [RFC 9110: Idempotent Methods](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2): HTTP method semantics and retry conditions; it does not define a particular provider's idempotency-key contract.

## Transactions

A transaction groups changes so they commit together or roll back together. A database rollback doesn't undo an email or a call to a separate service.

**Agent:** Identify what must change together and what happens outside the database. For a multi-write operation, force a failure between writes and check that neither change persists. If concurrent requests can violate the invariant, verify the relevant isolation or constraint behavior separately.

- **Guide** — [PostgreSQL: Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html): transaction blocks, rollback, and savepoints; use the docs for the deployed database and version.

## Boundary validation

Validation checks whether input meets the contract before the application uses it. A valid shape doesn't prove the caller is allowed to make the request or that a business invariant holds.

**Agent:** Validate at the trusted entry point, not only in the client. Test a well-formed request, a missing required value, a malformed value, and a well-formed value that breaks a business rule. Check that rejected requests cause no write and return a useful error without exposing private details.

- **Guide** — [OWASP: Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html): syntactic versus semantic checks; use separate authorization and context-appropriate protections.

## Compatible API changes

Compatibility means existing callers keep working under the contract they use. Even an additive field can break a caller that rejects unknown fields; changing errors or defaults can also change behavior without changing the shape.

**Agent:** Identify real consumers and inspect the old contract before changing it. Try representative old requests and client parsing against the new service. Record intentional breakage and a migration path rather than silently replacing the old behavior.

- **Guide** — [Google AIP-180: Backwards compatibility](https://google.aip.dev/180): useful categories of compatible and breaking changes; its rules target Google-style APIs, so check your own published contract.
