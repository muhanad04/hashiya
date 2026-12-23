# Background jobs and schedules

Queues, workers, nightly runs and long copies. Models usually get locking, delay and shutdown right, so this page is about what happens after that.

### Tell a bad job from a bad day

A wrong address fails for ever, and only that job should stop. A provider that is down, a revoked key or a rate limit fails **every** job. If each failure uses up an attempt, one hour's outage marks the whole queue as failed for good.

- Bad job (400, 404, 422): mark it failed with the reason, at once.
- Bad day (401, 403, 429, 5xx, no connection): do **not** count an attempt. Pause the whole queue, try one job every minute or so, and go on when it works. Tell a person if the key was refused.
- **The trap in this:** a single job that always times out looks like a bad day for ever and holds up everything behind it. If other jobs succeed, it is the job. Count its attempts after all, try a different job next, and give every job a last date.
- What cannot be read, matched or understood is a result too. It goes on a list that a person sees, never to a quiet status such as `ignored`.

> **Must.**
> **Check:** let the provider answer 401 for a day. Afterwards every job is still waiting, and one alarm was sent. Then let **one** job time out every time. The others still finish.

### Failed jobs have a way back

Keep the job, its last error with the cause (`error.cause` holds the network reason in Node), and a command that puts selected ones back. An alarm says that the list is not empty.

> **Must.** [AWS: Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs)

### Assume it dies between the effect and the note

The email went out, and the process stopped before writing "sent". So write "trying" with a stored key first, call with that key, then write the result. On return, a row still marked "trying" is **unknown**: ask the provider, or repeat with the same key.

- The key names the environment and the thing, such as `prod:renewal:2027-01:sub_81`. A bare row number repeats in a copied or rebuilt database, and the provider then drops real work.
- The key comes from the period that is due, not from the time of the run, so that tomorrow's run cannot repeat today's.

> **Must** for money, messages and anything a person sees. See [reliability](reliability.md).
> **Check:** kill the process right after the call. Run again. One effect.

### A claim expires

A worker takes a row with `FOR UPDATE SKIP LOCKED` and writes who holds it and until when. Do not keep the transaction open during a network call. Renew the claim during long work, and when writing the result check that it is still yours.

> **Must.** Or use `pg-boss` or `bullmq`, which do this.

### A nightly run can be late, doubled or missed

- Select what is **due and not done**, not "yesterday's". A run missed on Tuesday is then finished on Wednesday.
- Two runs at once must be harmless: claim each item, or hold a database lock for the run.
- One bad item does not stop the rest. Handle each by itself, and end with a summary: done, refused, unknown, skipped.
- After long downtime, decide what is still wanted. Nobody needs nine reminders at once.
- "Every night at 2:00" may happen twice or not at all when clocks change. Schedule in UTC, or in a zone without the change.
- Dates that repeat monthly are counted from the **first** date. 31 January plus a month is 28 February, and adding another month to that gives 28 March, not 31.

> **Must.**
> **Check:** skip a night, run twice at once, and stop it half-way. The records are the same as after one good run.

### Measure age, not length

The age of the oldest waiting job shows that customers are waiting. A list of 5,000 jobs may be normal. Send the alarm on age, and on a schedule that did not run at all.

> **Should.**

### Long copies show progress and resume

Work in small batches by key, save the last key, print the count and the rate, pause between batches, and turn off the statement time limit for that session only.

> **Must** above a few minutes.

### Clean up

Finished jobs hold addresses and text. Delete or empty them after a set time, and say how long.

> **Must** where they hold personal data.
