# Design and writing craft

[Topic index](../README.md#find-a-concept)

## Visual hierarchy

Visual hierarchy gives the reader an order: where they are, what's important, and what to do next. Size, weight, spacing, and position work together; making everything louder removes the distinction.

**Agent:** Name the screen's primary task and group related content before styling. Reuse the project's typography and spacing system. At narrow and wide widths, check that the page title, primary action, and supporting text remain distinct and that DOM reading order makes sense.

- **Example** — [GOV.UK Design System: Type scale](https://design-system.service.gov.uk/styles/type-scale/): a working type hierarchy; borrow the reasoning, not the exact scale or brand.

## Interaction states

An interface has states beyond the happy path: initial, loading, empty, error, and success. An empty result isn't a failed request, and a successful submission isn't the same as a pending one.

**Agent:** List the states reachable in the actual flow. Exercise an empty result, a slow response, and a failure; check that feedback is perceivable, next actions are clear, and recoverable input is preserved.

- **Example** — [GOV.UK Design System: Error summary](https://design-system.service.gov.uk/components/error-summary/): how one system surfaces and locates form errors; async feedback may need a different pattern.

## Documentation by reader need

A tutorial teaches through an example; a how-to solves a task; reference states a contract; explanation gives the reasoning. Mixing them can bury the answer under material the reader doesn't need.

**Agent:** Pick the reader's immediate question first. Put prerequisites and the shortest working path before optional detail. For a how-to, follow it from a clean starting state; for reference, spot-check examples and defaults against the real interface.

- **Guide** — [Diátaxis](https://diataxis.fr/): a framework for documentation by reader need; a small project doesn't need a separate site or folder for each type.

## Plain language

Plain language helps readers act without decoding internal terms. “Enter a valid date” names a problem; “Enter a date in DD/MM/YYYY format” also tells the reader how to recover.

**Agent:** Put the action first, name the object, and add the next step or constraint when it changes what the reader does. Read the copy in its real screen, message, or document; verify that unfamiliar acronyms are defined before use and links make sense on their own.

- **Guide** — [GOV.UK: Writing guidelines](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/): plain language and writing for scanning; apply the target project's terminology and locale.
