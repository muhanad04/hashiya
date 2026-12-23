---
name: hashiya
description: Short, testable conventions for building or reviewing web interfaces and the software behind them. Use when writing, changing or reviewing a button, form, dialog, menu, select, combobox, table, tabs, toast, upload, date picker or drag; layout, typography, colour, motion or visual direction; loading, empty and error states; Arabic, RTL or OMR formatting; and also APIs, database schema and migrations, retries and idempotency, queues and scheduled jobs, async races, authentication and permissions, tests, slow code, deploys, simulations, or LLM features. Open only the files a task needs.
---

# Hashiya

A hashiya (حاشية) is the note written in the margin of a manuscript. These are notes for the margin of your code: what usually goes wrong, the rule that prevents it, and how to check.

## Use it like this

1. The person's request and the project's own conventions come first. These files fill the gaps.
2. Find the task below and open only what it needs: usually one file for a control, two for a fix, four to six for a whole page or service. Do not read them all.
3. Build. Choose from [libraries.md](libraries.md) before writing something common by hand.
4. Check with the "Accept when" list or the **Check** lines, then with [review.md](review.md).

In the files, **Must** marks a defect if broken, **Should** a default you may leave for a reason you can state, and **Tune** a starting number.

## Find the file

| Whole piece | Open |
|---|---|
| A list people filter, edit and delete from | [table](components/table.md), [states](interface/states.md), [forms](interface/forms.md), [dialog](components/dialog.md), [layout](interface/layout.md) |
| A new page from nothing | [direction](interface/direction.md), [visual](interface/visual.md), [layout](interface/layout.md), [writing](interface/writing.md) |
| Something people book or reserve | [date and time](components/date-and-time.md), [forms](interface/forms.md), [states](interface/states.md), [data](engineering/data.md) |
| A list that several people change at once | [states](interface/states.md), [async](engineering/async.md), [input](interface/input.md), [arabic](interface/arabic.md) if texts mix |
| Something that runs at night or in a queue | [jobs](engineering/jobs.md), [reliability](engineering/reliability.md), [data](engineering/data.md) |
| A model that reads messages and acts | [agents](engineering/agents.md), [jobs](engineering/jobs.md), [security](engineering/security.md) |
| An endpoint that takes orders or money | [api](engineering/api.md), [reliability](engineering/reliability.md), [data](engineering/data.md), [security](engineering/security.md) |
| A review of a whole feature | [review](review.md) first, then only the files for parts it contains |
| A bug in code you did not write | [change](engineering/change.md), and the file for the part that is broken |

| Building | Open |
|---|---|
| Button, link that acts, async submit | [components/button.md](components/button.md) |
| Text, number, password, code input | [components/text-field.md](components/text-field.md) |
| Whole form, validation, submit | [interface/forms.md](interface/forms.md) |
| Select, autocomplete, search with suggestions | [components/select-and-combobox.md](components/select-and-combobox.md) |
| Checkbox, radio, switch | [components/toggle.md](components/toggle.md) |
| Modal, drawer, confirmation | [components/dialog.md](components/dialog.md) |
| Action menu, context menu | [components/menu.md](components/menu.md) |
| Popover, tooltip | [components/popover-and-tooltip.md](components/popover-and-tooltip.md) |
| Tabs | [components/tabs.md](components/tabs.md) |
| Accordion, expandable section, nav dropdown | [components/disclosure.md](components/disclosure.md) |
| Data table, bulk selection | [components/table.md](components/table.md) |
| Date, time, booking a slot | [components/date-and-time.md](components/date-and-time.md) |
| File or photo upload | [components/upload.md](components/upload.md) |
| Toast, status message | [components/toast.md](components/toast.md) |
| Drag, reorder, slider, resize | [components/drag.md](components/drag.md) |

| Working on | Open |
|---|---|
| Loading, empty, error, offline, undo, optimistic updates | [interface/states.md](interface/states.md) |
| Responsive layout, overflow, things that jump | [interface/layout.md](interface/layout.md) |
| Hierarchy, type, colour, dark theme, icons | [interface/visual.md](interface/visual.md) |
| A new look, or one that looks generated | [interface/direction.md](interface/direction.md) |
| Animation and transitions | [interface/motion.md](interface/motion.md) |
| Keyboard, focus, touch, cursors, text selection | [interface/input.md](interface/input.md) |
| Layering, z-index, Escape, click outside | [interface/overlays.md](interface/overlays.md) |
| Arabic, right-to-left, rial amounts, mixed text | [interface/arabic.md](interface/arabic.md) |
| Slow page, janky scroll, large bundle | [interface/rendering.md](interface/rendering.md) |
| Labels, errors, headings | [interface/writing.md](interface/writing.md) |
| "Can the browser do this now?" | [interface/platform.md](interface/platform.md) |
| Code for dialogs, popovers, accordions, list movement, dates | [interface/recipes.md](interface/recipes.md) |

| Working on | Open |
|---|---|
| Any edit to an existing codebase, a new dependency | [engineering/change.md](engineering/change.md) |
| Structure, abstractions, choosing an architecture | [engineering/design.md](engineering/design.md) |
| Races, cancellation, locks | [engineering/async.md](engineering/async.md) |
| Timeouts, retries, duplicates, webhooks | [engineering/reliability.md](engineering/reliability.md) |
| Queues, workers, nightly runs, long copies | [engineering/jobs.md](engineering/jobs.md) |
| Schema, migrations, transactions, money, time | [engineering/data.md](engineering/data.md) |
| HTTP endpoints | [engineering/api.md](engineering/api.md) |
| Accounts, permissions, untrusted input, secrets | [engineering/security.md](engineering/security.md) |
| Writing or fixing tests | [engineering/testing.md](engineering/testing.md) |
| Slow server or script | [engineering/performance.md](engineering/performance.md) |
| Deploy, logs, backups | [engineering/operations.md](engineering/operations.md) |
| Physics, numerics, canvas, editors | [engineering/simulation.md](engineering/simulation.md) |
| LLM features, agent instructions | [engineering/agents.md](engineering/agents.md) |

Weighing a decision: [laws.md](laws.md). Reading further: [resources.md](resources.md).

## If you open nothing else

Three strong agents did the same twelve jobs without this library. These are the mistakes that two or all three of them made, so look for them in your own work first.

1. **A bad day is not a bad job.** An outage or a revoked key must not use up the retries of everything in the queue. [jobs](engineering/jobs.md)
2. **Between the effect and the note about it, the process can die.** Write "trying" with a key, act, then write the result.
3. **What a model may do is checked in code,** with limits per person and per day, never on the sender's word. [agents](engineering/agents.md)
4. **Waiting ends by itself.** A server that never answers must not leave a dead form. Success is the record it returns, not any 2xx.
5. **Check size, type and limits before sending,** and make photos smaller. [upload](components/upload.md)
6. **While something is being saved, people keep typing.** Do not wipe it, and do not lose it.
7. **What covers the page holds the focus.** A drawer on a phone is a dialog.
8. **Direction is more than `inline-start`.** Slides, arrow keys and sideways icons need a sign. [arabic](interface/arabic.md)
9. **The view is in the address:** tab, sort, filter, search.
10. **Movement that starts by itself has a Pause** if it lasts over five seconds.
11. **Use the browser of today:** `Temporal`, `commandfor`, `closedby`, `popover="hint"`, `::details-content`, view transitions. [recipes](interface/recipes.md)
12. **Your first visual idea is everybody's.** Write it down, put it aside, and begin with the facts a customer needs. [direction](interface/direction.md)

And the old ones that still cause most damage in code by people: pressing twice does it twice, focus falls to nowhere, things jump, permission is checked only on the page, the database does not enforce the rule, nothing was tried with one, none and five hundred.
