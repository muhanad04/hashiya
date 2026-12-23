# Async code and concurrency

Anything where two things can happen in an order you did not expect.

### Assume any `await` lets the world change

Between reading and writing, someone else may have written. Check again, or make the check and the write one step.

```js
// Wrong: two requests both read 1, both sell the last item
const { stock } = await db.item(id); if (stock > 0) await db.setStock(id, stock - 1)
// Right: the database decides
UPDATE item SET stock = stock - 1 WHERE id = $1 AND stock > 0   -- then look at the row count
```

> **Must.**
> **Check:** run the operation 50 times at once and count the results.

### Only the latest answer counts

Typing "mus" then "muscat" starts two requests, and the first may arrive last. Abort the old one, and also compare the answer with the current question before using it.

```js
let controller
async function search(q) {
  controller?.abort()
  const mine = (controller = new AbortController())
  const res = await fetch(`/search?q=${encodeURIComponent(q)}`,
    { signal: AbortSignal.any([mine.signal, AbortSignal.timeout(8000)]) })
  const data = await res.json()
  if (mine === controller) show(data)
}
```

An aborted request rejects with `AbortError`. That is not an error to show. In React, prefer TanStack Query or SWR, which do this.

> **Must.**
> **Check:** delay the first response by 3 seconds in a mock.

### Everything that waits has a limit

Requests, locks, queue jobs, child processes. `fetch` has no timeout of its own: use `AbortSignal.timeout(ms)`. Pass one deadline down the chain instead of starting a new timer at each step.

> **Must.** How to choose the number: [reliability](reliability.md)

### Limit how much runs at once

`Promise.all` over 10,000 items opens 10,000 connections. Use `p-limit`, a worker pool or batches. Every queue has a maximum length and a rule for when it is full: wait, drop or refuse.

> **Must.**
> **Check:** feed ten times the normal input and watch memory and open connections.

### Do not leave promises alone

Await them, return them, or attach a handler and say why. `Promise.all` rejects on the first failure while the others keep running. Use `Promise.allSettled` when you need every result. `forEach` does not wait for an async function, `for…of` does.

> **Must.** Lint rule: `@typescript-eslint/no-floating-promises`

### Do not block the event loop

One slow synchronous job in Node stops every user. Keep work per request small, avoid the `Sync` functions in servers, limit input size, and move heavy computation to a worker or a job. Python's `asyncio` has the same problem with ordinary blocking calls.

> **Must.** [Node: Don't block the event loop](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop)

### Share less, then lock well

Prefer messages, immutable data or one owner. If you must lock: hold it briefly, never across a network call, always take several locks in the same order, and release in `finally`. In a browser, Web Locks prevent two tabs doing the same job.

> **Must.** Different orders cause deadlock.

### A lock across machines can expire while you hold it

A pause or a slow disk outlasts the lease, and two workers believe they own the job. Let the database enforce the rule with a unique key or a version number, and use the lock only to avoid wasted work.

> **Must.**

### Clean up on the way out

Clear timers, listeners, subscriptions and streams when the component, request or process ends. On a stop signal, refuse new work, finish or hand back current work within a limit, then exit.

> **Must.**
> **Check:** open and close the view 50 times. The listener count is flat.

### Test order on purpose

Control the clock and the responses, and run both orders. A test that passes with `sleep(100)` proves nothing.

> **Should.** Vitest and pytest have fake timers. For generated interleavings, fast-check has a scheduler.
