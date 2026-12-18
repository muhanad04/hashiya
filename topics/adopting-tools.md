# Adopting emerging tools

[Languages and framework watchlist](../drawers/languages-and-frameworks.md)

## Maturity and migration

A tool can have a stable core while its adapter, plugin, or required target is prerelease. A version number alone says little about long-term support, breaking migration cost, or whether someone can own it after the first prototype.

**Agent:** Record the existing baseline, supported toolchain, real integration risk, and exit plan. Check official release notes and support policies for the exact versions. Run one end-to-end slice with the target runtime, deployment, and required dependencies before recommending adoption; compare the result against the existing stack.

- **Example** — [Node.js release schedule](https://nodejs.org/en/about/previous-releases): a concrete distinction between release lines, LTS, and end of life; other projects may publish different guarantees.

## Proof boundaries

A formal proof establishes a specified property under a stated model and assumptions. It doesn't establish that the specification captured every requirement, or that every compiler pass, dependency, and deployment condition is covered.

**Agent:** State the property, assumptions, trusted components, and where the proof stops. Add observable tests for failure paths outside the model. Report whether you proved a property, checked a finite model, or merely ran examples; those results are not interchangeable.

- **Example** — [CompCert documentation](https://compcert.org/man/manual001.html): an example of a compiler whose correctness claims have a defined scope; inspect which steps and assumptions the theorem covers.
