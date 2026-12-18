# Testing, debugging, and performance

**Open for:** reproducing a bug, choosing a test boundary, measuring a slowdown, or debugging flaky behavior.

**Know first:** [Reproduction](../topics/testing-and-debugging.md#reproduction) · [Test boundaries](../topics/testing-and-debugging.md#test-boundaries) · [Performance baselines](../topics/testing-and-debugging.md#performance-baselines) · [Budgets and bottlenecks](../topics/testing-and-debugging.md#budgets-and-bottlenecks).

**Agent:** Reproduce with a stable input. Test the cheapest real boundary that reaches the risk. Compare measurements under the same conditions; record what you ran and what remains unverified.

## Test design and tooling

| Open | Reach for it when |
| --- | --- |
| [Playwright best practices](https://playwright.dev/docs/best-practices) | Exercising user-visible web behavior with isolated tests and resilient locators. |
| [Testing Library](https://testing-library.com/docs/guiding-principles/) | Testing components through the queries and events users depend on. |
| [Vitest](https://vitest.dev/guide/) | Running focused tests in a Vite-aligned JavaScript or TypeScript project. |
| [pytest](https://docs.pytest.org/en/stable/) | Using Python fixtures and parametrized tests. |
| [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) | Checking Python invariants across generated cases, with smaller failing examples. |
| [fast-check](https://fast-check.dev/) | Checking JavaScript and TypeScript properties across generated inputs. |
| [Testcontainers](https://testcontainers.com/) | Using disposable real databases or services in integration tests. |
| [Pact](https://docs.pact.io/) | Checking independently deployed consumers and providers against shared contracts. |
| [Mock Service Worker](https://mswjs.io/docs/) | Exercising request states without mocking the code under test. |

## Measure and debug

| Open | Reach for it when |
| --- | --- |
| [Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/) | Tracing where the browser spends time, rather than guessing from screenshots. |
| [Web Vitals](https://web.dev/articles/vitals) | Interpreting user-facing loading, interaction, and visual stability signals. |
| [k6](https://grafana.com/docs/k6/latest/) | Running a bounded load test against an approved environment. |
| [hyperfine](https://github.com/sharkdp/hyperfine) | Repeating comparable local command benchmarks with warmup controls. |
| [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) | Gathering diagnostic lab signals; the score is not production evidence. |

## Efficiency and regression budgets

| Open | Reach for it when |
| --- | --- |
| [web.dev: Performance budgets](https://web.dev/articles/performance-budgets-101) | Setting limits for page weight, requests, or timing before adding dependencies. |
| [Brendan Gregg: Systems Performance](https://www.brendangregg.com/systems-performance-2nd-edition-book.html) | Diagnosing system bottlenecks with a methodology rather than tuning random settings. |
| [Linux perf wiki](https://perfwiki.github.io/main/) | Profiling CPU behavior with hardware and software counters; account for permissions and overhead. |
| [Flame graphs](https://www.brendangregg.com/flamegraphs.html) | Visualizing sampled stack costs; bar width is sample weight, not elapsed time order. |
| [pyperf](https://pyperf.readthedocs.io/en/latest/) | Designing repeatable Python microbenchmarks, with calibration and run metadata. |
| [Google Benchmark](https://github.com/google/benchmark) | Repeating C++ microbenchmarks while controlling setup and compiler optimization effects. |
| [Go diagnostics](https://go.dev/doc/diagnostics) | Choosing Go profiles, traces, or runtime metrics for an observed symptom. |
| [Node.js: Profiling applications](https://nodejs.org/learn/getting-started/profiling) | Measuring where a Node process spends CPU time before changing hot paths. |
| [SQLite EXPLAIN QUERY PLAN](https://sqlite.org/eqp.html) | Seeing query and index choices; don't depend on the diagnostic output format. |
| [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) | Comparing query plans and cardinality assumptions; `ANALYZE` executes the statement. |
| [bundlephobia](https://bundlephobia.com/) | Estimating package weight before adoption; measure the actual built route and runtime cost too. |
