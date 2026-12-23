# Code and system design

Principles with their limits, and patterns with their price. For named laws, read [laws](../laws.md).

### Prefer the simplest thing that meets today's need

Solve the case in front of you. Leave room by keeping parts separate, not by adding options, layers or plug-ins for a future nobody has asked for.

> **Should.** KISS and YAGNI. They do not excuse skipping validation, backups or access checks, which are needed today.
> **Check:** delete each abstraction in your head. If nothing gets worse, delete it in the code.

### Remove repeated knowledge, not repeated lines

If two places must always change together, make them one. If they only look alike, leave them. When shared code collects flags for each caller, put it back into the callers and start again.

> **Should.** Three uses is a common point to look for the shared part. [The wrong abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction)

### Each fact has one home

Store a thing once and derive the rest: totals, counts, "is late". A copy kept for speed has a named owner and a way to rebuild it.

> **Must.**
> **Check:** for each piece of state ask which other piece could disagree with it.

### Make wrong states impossible

Parse input at the edge into precise types, then trust it inside. Use a tagged union instead of five optional fields, and separate types for things that must not be mixed, such as `UserId` and `OrderId`, or rials and baisa.

> **Should.** [Parse, don't validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/)

### Fail early and loudly inside, gently at the edge

Check configuration at start-up. Throw on broken assumptions in your own code. At the boundary with people, turn that into a clear message and keep the rest working. Do not catch what you cannot handle.

> **Must.**
> **Check:** remove one environment variable. The program refuses to start and names it.

### Keep decisions apart from input and output

Put rules in plain functions that take values and return values. Let a thin outer layer talk to the database, the clock and the network, and pass those in. Most of what dependency injection and hexagonal architecture promise comes from this alone.

> **Should.** Skip it for scripts and simple create-read-update screens, where it adds files and no safety.

### Keep what changes together close together

Group by feature rather than by kind of file. A reader should understand a behaviour without opening six files.

> **Should.** Follow the project's existing layout first.

### Start with one deployable

A single application with clear internal modules and one database serves most products for years. Split out a service when a part needs its own scaling, release rhythm, language or team, and can own its data.

> **Should.** [Monolith first](https://martinfowler.com/bliki/MonolithFirst.html), offered by its author as tentative advice.

### Patterns and their price

| Reach for | When | Not when | It costs |
|---|---|---|---|
| Cache | The same slow read repeats and slightly old is fine | You cannot say when it becomes wrong | Stale data, a second truth |
| Queue | Work can happen after the reply | The person needs the result now | Duplicates, order, a dead-letter process |
| Events | Several parts react and the sender should not know them | One caller, one receiver | Hard to follow, eventual consistency |
| Read replica | Reads dominate | People must see their own write at once | Lag |
| Sharding | One machine truly cannot hold the writes | An index or a bigger machine would do | Joins, transactions, moving data |
| Serverless | Uneven traffic, short jobs | Long work, steady load, open connections | Cold starts, limits, lock-in |
| Microservices | Several teams blocked by each other | One team | Network failures, tracing, versioning |
| Event sourcing | History is the product, as in a ledger | You only want an audit trail | Replays, schema history |
| State machine | More than about five states, or timers | Two booleans that cannot conflict | A library and some ceremony |

> **Should.** Longer treatments: [Azure: Cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)

### Write down decisions that are hard to reverse

Half a page: the situation, the choice, what was rejected, what follows. Database, framework, tenancy, identity and public interface deserve it. Button colour does not.

> **Should.** [Architecture decision records](https://adr.github.io/)
