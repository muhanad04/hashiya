# Data and APIs

**Open for:** modeling a contract, parsing or validating inputs, storing data, or integrating services safely.

**Know first:** [Retries and idempotency](../topics/data-and-apis.md#idempotency-and-retries) · [Transactions](../topics/data-and-apis.md#transactions) · [Validation](../topics/data-and-apis.md#boundary-validation) · [Compatibility](../topics/data-and-apis.md#compatible-api-changes).

**Agent:** Check the producer and consumer contracts. Validate at the trusted boundary, enforce invariants in storage where possible, and use existing parsers. Test malformed input, duplicate submissions, and an old client before changing the contract.

## Standards and conventions

| Open | Reach for it when |
| --- | --- |
| [OpenAPI](https://spec.openapis.org/oas/latest.html) | Describing HTTP operations for users, generators, and contract tools. |
| [JSON Schema](https://json-schema.org/learn/getting-started-step-by-step) | Describing document shape; match the draft to your validator. |
| [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) | Returning interoperable machine-readable HTTP errors. |
| [GraphQL specs](https://spec.graphql.org/) | Checking schema, validation, or execution semantics for GraphQL. |
| [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest) | Describing event channels, messages, and operations. |
| [Unicode CLDR](https://cldr.unicode.org/) | Finding locale data instead of making up name, date, or number rules. |

## Use before building

| Open | Reach for it when |
| --- | --- |
| [Zod](https://zod.dev/) | TypeScript runtime validation with inferred types. |
| [Ajv](https://ajv.js.org/) | Validating standard JSON Schema in JavaScript; match draft and output mode. |
| [Pydantic](https://pydantic.dev/docs/validation/latest/get-started/) | Python data validation; decide explicitly where coercion is allowed. |
| [SQLite: When to use](https://www.sqlite.org/whentouse.html) | Deciding between an embedded database and a client/server database. |
| [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) | Protecting uniqueness, ownership relationships, and other storage invariants. |
| [DuckDB](https://duckdb.org/docs/stable/) | Querying local analytical data or columnar files without a server. |
| [Apache Arrow](https://arrow.apache.org/docs/) | Interchanging columnar data without inventing a memory format. |
| [Papa Parse](https://www.papaparse.com/docs) | Reading CSV in JavaScript without splitting on commas by hand. |
| [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests) | Seeing a concrete provider contract; do not generalize its keys or expiry. |
