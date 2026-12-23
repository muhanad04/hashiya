---
name: hashiya
description: Short, testable conventions for building or reviewing web interfaces and the software behind them. Use when writing, changing or reviewing a button, form, dialog, menu, select, combobox, table, tabs, toast or drag; layout, typography, colour, motion or visual direction; loading, empty and error states; Arabic, RTL or OMR formatting; and also APIs, database schema and migrations, retries and idempotency, async races, authentication and permissions, tests, slow code, deploys, simulations, or LLM features. Open only the files a task needs.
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

| Working on | Open |
|---|---|
| Any edit to an existing codebase, a new dependency | [engineering/change.md](engineering/change.md) |
| Structure, abstractions, choosing an architecture | [engineering/design.md](engineering/design.md) |
| Races, cancellation, queues, locks | [engineering/async.md](engineering/async.md) |
| Timeouts, retries, duplicates, webhooks | [engineering/reliability.md](engineering/reliability.md) |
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

These are missed most often, by people and by models.

1. **Every request has five endings:** success, empty, failure, slow, and an answer that arrives after a newer one.
2. **Pressing twice must not do it twice.** Guard in the interface and again on the server.
3. **Typed text is never lost** to an error, a sign-out or Back.
4. **Focus always goes somewhere sensible** after something opens, closes or is deleted.
5. **Nothing jumps:** reserve space for images, loading labels, bold labels and scrollbars.
6. **Name the properties you animate**, and make motion optional and interruptible.
7. **Use the native element first:** `button`, `a`, `label`, `dialog`, `popover`, `details`, `input`.
8. **Try the worst content:** none, one, five hundred, a 60-character word, Arabic.
9. **Check permission on the server for the exact record.**
10. **Rules that must hold live in the database**, not in an `if` before the insert.
11. **Everything that waits has a time limit, and everything that repeats has a count limit.**
12. **Reuse before writing**, and say what you did not check.
