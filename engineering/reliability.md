# Calls that can fail

Timeouts, retries, duplicates and overload. For any code that talks to something over a network.

### Give every call a timeout

Look at how long the service really takes. If you can accept one false alarm in a thousand, use its 99.9th percentile, with a margin for distant clients. Cover connecting as well as reading. A default of 30 seconds usually means nobody chose it.

> **Must.** [AWS: Timeouts, retries and backoff](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)
> **Check:** point the client at a server that accepts and never answers.

### Retry only what is safe and may help

| Result | Retry? |
|---|---|
| Connection refused, 502, 503, 504 | Yes, if repeating is safe |
| 429 | Yes, after `Retry-After` |
| Timeout | Only if repeating is safe. It may have worked |
| 400, 401, 403, 404, 422 | No. The same request fails the same way |

GET, HEAD, PUT and DELETE are defined as safe to repeat. POST is not, unless it carries a key.

> **Must.** [RFC 9110, 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)

### Wait longer each time, by a random amount

`delay = random(0, min(cap, base * 2 ** attempt))`. Two or three attempts are usually enough. Without the random part, every client returns at the same moment. Use `p-retry`, `tenacity` or the client's own setting.

> **Must.**

### Retry in one layer

Five layers that each try three times can hit the database 243 times for one click. Choose one layer, and give the whole process a budget so that retries stop during an outage.

> **Must.** Same source. [Google SRE: Cascading failures](https://sre.google/sre-book/addressing-cascading-failures/)

### Make repeats harmless

Create a key on the client once per **intention**, when the form opens, not once per request. Send it as `Idempotency-Key`. On the server, in one transaction:

1. Insert the key, the user and a hash of the body into a table with a **unique** constraint. A simultaneous duplicate waits here.
2. Do the work, store the response beside the key, commit.
3. If the key was already there with the same hash, return the stored response. With a different hash, answer 422.

If the work calls another service, it cannot share your transaction:

1. Commit the row as **pending**, with a key of its own for that service. Then call, outside any transaction.
2. A timeout means **unknown**, never failed. The row stays pending.
3. A repeat finds the pending row and calls again with the same stored key, which finishes the first attempt instead of adding a second. Stop when the service may have forgotten the key. Stripe may drop it after 24 hours.
4. A job settles what stays pending, by asking the service.

> **Must** for payments, orders, sending and anything that creates. The header is an [IETF draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) (version 09, November 2026), not yet a standard. [Stripe](https://docs.stripe.com/api/idempotent_requests) shows a working contract.
> **Check:** drop the response after the server commits, then retry. One row, same answer.

### Expect every message twice

Queues and webhooks deliver at least once, and not always in order. Record the message ID with a unique constraint in the same transaction as its effect. Fetch the current state instead of trusting the order, and let a status only move forward, checked in the `UPDATE` itself.

For a webhook:

- Check the signature over the **raw bytes**, before any JSON parser, with a constant-time comparison such as `timingSafeEqual`.
- It can arrive before your own call to the service has returned. Keep a message that matches nothing yet, or answer with an error so that it is sent again.
- Answer quickly and do long work afterwards.

> **Must.**
> **Check:** send the same webhook twice, and an older one after a newer one.

### Do not write to two systems and hope

Saving to the database and then publishing a message fails half-way sooner or later. Write the message to an outbox table in the same transaction, and let a worker send it.

> **Must** when losing the message matters.

### Fail small

Decide which features may disappear when a dependency is down, and show the page without them. Separate their connection pools and limits, so that a slow report cannot take the pool that login needs. Refuse excess work early with 503 instead of accepting it and timing out.

> **Should.** A circuit breaker helps when a dependency is slow to fail. It also adds a mode that is hard to test, so a retry budget is often enough.

### Spread out what happens together

Give scheduled jobs and cache expiry some random offset. When a popular cache entry expires, let one request rebuild it while others get the old value.

> **Should.**

### Say what recovery means

Agree on how much data may be lost and how long it may be down. Then restore a backup and time it. See [operations](operations.md).

> **Must** for anything a business runs on.
