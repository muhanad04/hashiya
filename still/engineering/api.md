# HTTP interfaces

Designing endpoints other code will call.

### Decide who depends on it first

List the callers and whether you can change them. A private endpoint for your own page can change with it. A public one is a promise.

> **Must.**

### Use methods and codes for what they mean

GET changes nothing. PUT and DELETE can be repeated. 201 for created, with its address. 202 when work continues. 400 malformed, 401 not signed in, 403 not allowed, 404 absent or hidden, 409 conflict, 422 understood but wrong, 429 too many, 503 try later. Never 200 with an error inside.

> **Must.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)

### One shape for errors

`application/problem+json` with `type`, `title`, `status` and `detail`, plus your own `errors` map by field and a request ID. Programs branch on `type`, never on the words.

> **Should.** [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)
> **Check:** cause five kinds of failure. The same parser reads them all, and none leaks a query or a path.

### Validate on the way in

Types, ranges, lengths, allowed values and total size, with a schema library. Refuse unknown fields on writes, so that `isAdmin: true` cannot slip through. Generate documentation and client types from the same schema.

> **Must.** Zod, Valibot, Ajv or Pydantic.

### Lists are always limited

A default and a maximum page size, a stable order, and a cursor for the next page. Return `{ items, nextCursor }` rather than a bare array, so that you can add fields later.

> **Must.** See [data](data.md)

### Add, do not change

Safe: a new optional field in requests, a new field in responses, a new endpoint. Breaking: removing, renaming, tightening validation, changing a type, a default, the order or the meaning. A new value in an enum breaks strict clients. When you must break, run both, announce a date, and watch who still calls the old one.

> **Must** for public interfaces. [Google AIP-180](https://google.aip.dev/180)

### Long work gets a job

Answer 202 with a job address that reports progress, result and failure. Do not hold a request open for minutes.

> **Should.**

### Live updates: pick the smallest thing

Polling every 10 to 30 seconds is enough for most dashboards. Server-sent events for one-way streams. WebSockets when both sides talk often. All need reconnecting with random delay, a way to catch up on what was missed, and a check that the person may still see the data.

> **Should.**

### Limit how often

Per user or key, and stricter on login, search and anything that costs money or sends a message. An open endpoint that texts any number is billed to you. Answer 429 with `Retry-After`.

> **Must** on public endpoints.

### Cache on purpose

`Cache-Control: no-store` for personal data, `immutable` with a hash in the name for built files, and `ETag` for the rest. `Vary` on whatever changes the answer.

> **Must** for personal data. A shared cache that stores one person's page shows it to the next.
