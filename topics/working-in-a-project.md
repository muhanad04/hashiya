# Working in a project

[Topic index](../README.md#find-a-concept)

## Acceptance criteria

A request names a desired outcome; acceptance criteria say what someone can observe when it is met. “Make search better” is a direction. “Partial titles return the expected item in the first five results” is a check.

**Agent:** Identify the actor, the task, the observable result, and what must stay unchanged. State reversible assumptions and ask before guessing about costly, irreversible, or unauthorized decisions. Before handoff, match each criterion to a result or mark it unverified.

- **Guide** — [GOV.UK: Understand users and their needs](https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs): ground the task in a real user need; it doesn't define acceptance criteria for your feature.

## Entry points and contracts

An entry point is where the user, caller, or job actually starts. A contract is the behavior callers depend on: inputs, outputs, errors, or side effects. Fixing a helper proves little if the real path never reaches it.

**Agent:** Trace one real entry point to its handler and downstream dependencies. Inspect a nearby working example and its callers before changing the interface. Run the changed path through its real entry point and compare the output and errors callers rely on.

- **Guide** — [Google: What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html): review functionality and design in context; inspect the target project's actual callers for its contract.

## Small, reversible changes

A small change has one reviewable purpose. Reversible means undoing its effects is understood; reverting software alone doesn't undo a data migration or an email.

**Agent:** Inspect local changes before editing, preserve unrelated work, and keep refactors separate unless they are necessary for the requested outcome. Review the final diff file by file and name any effect that a code revert would not undo.

- **Guide** — [Google: Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): ways to split reviewable changes; keep changes together when splitting would break a contract.

## Dependency fit

A dependency buys capability in exchange for integration, maintenance, and upgrade costs. The best fit may already exist in the project or standard library.

**Agent:** Compare the existing solution and the candidate against the missing behavior. Before adding a package, verify supported versions, maintenance, license, transitive footprint, and installation in a clean environment. For copied assets or code, record provenance and confirm reuse terms rather than assuming public visibility grants permission.

- **Guide** — [OpenSSF: Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software): signals for evaluating a dependency; combine them with your compatibility and licensing requirements.
