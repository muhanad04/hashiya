# Testing and debugging

[Topic index](../README.md#find-a-concept)

## Reproduction

A reproduction is a repeatable path from known inputs to a symptom. A plausible explanation without that path is still a hypothesis.

**Agent:** Capture the input, relevant version or environment, observed result, and expected result. Shrink the example until removing more loses the symptom. If it is feasible to make an automated regression test, see it fail before the fix and pass after it; otherwise report what you couldn't reproduce.

- **Guide** — [Stack Overflow: Minimal reproducible example](https://stackoverflow.com/help/minimal-reproducible-example): how to isolate a report while keeping it runnable; intermittent failures may also need traces or repeated trials.

## Test boundaries

Focused tests isolate rules. Integration tests check that components agree at a boundary. End-to-end tests check a real journey, but can be slower and harder to diagnose.

**Agent:** Pick the cheapest test that reaches the actual risk. If the risk is a database constraint, query the real test database; if it's a user flow, verify the normal entry point. Include a meaningful failure case and assert the visible result or state change.

- **Guide** — [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html): test boundaries and feedback costs; treat the mix as a heuristic, not a quota.

## Performance baselines

A baseline is a measurement under stated conditions. Comparing one fast local run against a different workload doesn't show an improvement.

**Agent:** Record the workload, environment, metric, and baseline before optimizing. Repeat the same workload after the change and compare the relevant distribution when tail latency matters. Verify the bottleneck with evidence before adding caching or concurrency.

- **Guide** — [Google SRE: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/): user-facing signals and latency distributions; use local or field measurements appropriate to the system.
