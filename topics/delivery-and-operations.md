# Delivery and operations

[Topic index](../README.md#find-a-concept)

## Reversible rollouts

A rollout controls who receives a change and when. A canary limits exposure while comparing the new release to a baseline; it only helps if signals and stop conditions are defined.

**Agent:** Decide how to deploy, what signal stops the rollout, and how to revert or roll forward before shipping. In a safe environment, verify both the new path and the rollback path. Check that compatibility with already-written data survives a revert.

- **Guide** — [Google SRE Workbook: Canarying Releases](https://sre.google/workbook/canarying-releases/): compare a candidate to a control; small or low-traffic deployments may need a simpler staged check.

## Compatible migrations

During a rolling deploy, old and new application versions may touch the same database. A schema change that works after the deploy can fail while both versions are live.

**Agent:** Separate additive changes, backfill, switching readers or writers, and removal when coexistence matters. Test old and new application versions against the transition schema. Verify backfill progress and decide what failure means before tightening constraints or dropping old data.

- **Guide** — [Martin Fowler: Parallel Change](https://martinfowler.com/bliki/ParallelChange.html): expand, migrate, and contract; verify locks and migration behavior for your database.

## Restore confidence

A backup is an artifact; recovery is a working process. A successful backup job doesn't establish that someone can restore usable data within the required window.

**Agent:** Check the acceptable data-loss window and recovery time with the owner. Restore a representative backup into an isolated environment and verify data integrity, access, and one real workflow. Record how long it took and who can repeat it.

- **Guide** — [PostgreSQL: Backup and Restore](https://www.postgresql.org/docs/current/backup.html): backup approaches and recovery options for PostgreSQL; follow the deployed engine and provider's procedures.
