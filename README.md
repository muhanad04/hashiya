<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="brand/readme-dark.svg">
<img src="brand/readme-light.svg" width="1280" alt="Hashiya: interface and engineering conventions for coding agents, each with a way to check it. A pen writes code in the centre of a manuscript page and five correcting notes in its margin.">
</picture>
</p>

Coding agents make convincing screens and forget what happens between them: the second click, the failed request, the closed dialog that drops the keyboard focus. Hashiya is a set of short files that say what goes wrong, how to do it right, and how to check. An agent opens the few that match its task.

[Read it on the web](https://muhanad04.github.io/hashiya/) · [Start at SKILL.md](skills/hashiya/SKILL.md)

## Give it to an agent

```sh
npx skills add muhanad04/hashiya
```

This works for Claude Code, Codex, Cursor and [other agents that read skills](https://agentskills.io). To do it by hand, copy `skills/hashiya` into `.claude/skills/` or `.agents/skills/`. For a tool that reads only `AGENTS.md`, keep the folder in your project and add one line there:

> Before building UI, APIs or data code, find the matching file in `docs/hashiya/SKILL.md`.

Then ask for work as usual. To aim it yourself: "Build the invoice dialog. Use hashiya, and report the *Accept when* list."

## What is inside

| Folder | Covers |
|---|---|
| [components](skills/hashiya/components) | Button, text field, select and combobox, checkbox and switch, dialog, menu, popover and tooltip, tabs, disclosure, table, date and slot, file upload, toast, drag. Each has when to use it, what to build on, states, keyboard, touch, motion, edge cases and a list to accept it by |
| [interface](skills/hashiya/interface) | States and recovery, forms, layout, type and colour, visual direction, motion, input, layers, Arabic and right-to-left, browser speed, wording, what browsers can do now, and working code for the newest parts |
| [engineering](skills/hashiya/engineering) | Changing existing code, design, async, reliability, background jobs, data, APIs, security, testing, performance, operations, simulation, and features built on models |
| Across everything | [Laws and their limits](skills/hashiya/laws.md), [libraries to use before writing your own](skills/hashiya/libraries.md), [how to check your work](skills/hashiya/review.md), [further reading](skills/hashiya/resources.md) |

A rule looks like this:

> ### It can be interrupted
>
> A second press during the movement continues from the current position, or reverses. CSS transitions and springs do this. Keyframes restart from the beginning.
>
> > **Must.**
> > **Check:** press the toggle six times fast. There are no jumps and the final state is right.

**Must** is a defect if broken. **Should** is a default you can leave with a reason. **Tune** is a starting number.

## What it changed in a test

In December 2026, one strong model did six jobs that the rules were not written for: three times with nothing, and three times with Hashiya beside it. Another agent, not told which was which, scored each answer on 20 points. The list of points came from an agent that had not seen the library.

| Job, three runs each | Without, of 60 | With, of 60 |
|---|---|---|
| A clinic's booking page | 45 | 58 |
| A front desk's shared list | 51 | 56 |
| A page for a clock repair shop | 39 | 46 |
| Nightly card charges | 56 | 55 |
| Sharing a document by link and email | 42 | 52 |
| Reading supplier invoices from email | 40 | 42 |
| **All, of 360** | **273 (76%)** | **309 (86%)** |

The gain is clear on pages and on sharing, and there is none on charges, where the model alone was already good. It costs about a third more tokens and a quarter more time. Three runs per side is still a small test. The jobs, the lists, every score and the limits are in [evals](evals/README.md).

## The name

Hashiya, حاشية, is Arabic for a margin and for the notes scholars wrote in it. The text stayed in the centre of the page, and corrections gathered around it, often at a slant.

## Change something

Each file is plain Markdown. [AGENTS.md](AGENTS.md) has the few rules for editing, for people and agents alike.
