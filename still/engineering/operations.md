# Shipping and running

Configuration, releases, logs and recovery, sized for small teams.

### The same build everywhere

Build once and move that artefact from test to production. What differs comes from the environment, is checked at start-up, and is listed in an example file without secrets.

> **Must.** [The Twelve-Factor App](https://12factor.net/), config and dev/prod parity

### Every release can be taken back

Before shipping, know how to return to the last version and whether the data would still fit it. Release a risky change behind a flag, or to a few people first, with a number that says stop. Remove the flag when done.

> **Must.**
> **Check:** go back one version in a test environment, with new data present.

### Pipeline order

Format, lint, types, unit tests, build, integration tests, a few browser tests. Quick ones first. It must pass from a clean checkout with the lockfile.

> **Should.** Pin third-party actions to a full commit, and give the token the least it needs.

### Logs a machine can read

One JSON object per event with time, level, message, request ID and the IDs involved. No personal data, no secrets. An error is logged once, where it is handled.

> **Should.** Pino or structlog.
> **Check:** starting from one user's complaint, find the request in two minutes.

### Watch what users feel

How many requests, how many fail, how long they take, how full things are. Alert on symptoms that someone must act on now, and send the rest to a report. An alert that is always ignored is worse than none.

> **Should.** OpenTelemetry keeps you free to change the vendor.

### Two health questions

"Is this process alive?" must not depend on the database, or one database problem restarts everything. "Can it take traffic?" may.

> **Must** behind a load balancer.

### Stop gently

On SIGTERM: stop accepting, finish what is running within the platform's limit, close connections, exit. In a container, run the program directly so that it receives the signal.

> **Must.**
> **Check:** deploy while a script sends requests. None fail.

### A backup is a restore you have done

Automatic, encrypted, in another account or place, kept long enough to notice a quiet mistake. Restore it on a schedule and write down how long it took. Agree on two numbers with the owner: how much work may be lost, and how long it may be down.

> **Must.** [PostgreSQL: Point-in-time recovery](https://www.postgresql.org/docs/current/continuous-archiving.html)

### Dangerous commands ask first

Deletes, migrations and mass messages print what they would do, need a flag to do it, work in batches, can be stopped and continued, and cannot run on production by accident.

> **Must.**

### After an incident

Write what happened, when, what made it possible and what will change, without naming a person as the cause.

> **Should.**

### Choose the smallest thing that works

A managed platform or one server with Docker Compose serves most small businesses. Kubernetes, a service mesh and several regions each need someone to look after them.

> **Should.**

### Version numbers are for the people who upgrade

Breaking, new, fix. Write a changelog in words, not a list of commits.

> **Should** for anything others install. [Semantic versioning](https://semver.org/), [Keep a changelog](https://keepachangelog.com/en/1.1.0/)
