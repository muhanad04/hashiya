# High-assurance engineering

[Software engineering drawer](../drawers/software-engineering.md#safety-critical-and-high-assurance-engineering)

## Traceability

Traceability connects a requirement to the change that satisfies it and the evidence that checks it. Verification asks whether the system meets the stated requirements; validation asks whether it serves its intended use. One can pass without the other.

**Agent:** Identify which requirements and standard revisions actually apply before citing them. Map each affected requirement to a test, inspection, or analysis and record the result. Leave missing evidence visible. A checklist or a model response is not an assurance sign-off.

- **Guide** — [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/): verification and validation practices; tailor them to the system and the controlling standard.

## Bounded behavior

A bounded operation has a stated limit on work, memory, time, or retries. The limit is useful only if behavior at the boundary is explicit. For example, stopping work after the last retry still needs a defined result and recovery path.

**Agent:** Identify loops, queues, timeouts, and retries that might run beyond the budget. Test just below, at, and past the limit, and observe the returned error and side effects. Treat a language- or project-specific restriction as applicable only in its stated context.

- **Guide** — [JPL: The Power of Ten](https://spinroot.com/gerard/pdf/P10.pdf): constraints that make safety-critical C easier to analyze, not blanket rules for every application or language.
