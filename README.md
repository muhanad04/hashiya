<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="brand/readme-dark.svg">
<img src="brand/readme-light.svg" width="1280" alt="Hashiya: interface and engineering conventions for coding agents, each with a way to check it. A manuscript page shows code in the centre with five correcting notes in its margin.">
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
| [components](skills/hashiya/components) | Button, text field, select and combobox, checkbox and switch, dialog, menu, popover and tooltip, tabs, disclosure, table, toast, drag. Each has when to use it, what to build on, states, keyboard, touch, motion, edge cases and a list to accept it by |
| [interface](skills/hashiya/interface) | States and recovery, forms, layout, type and colour, visual direction, motion, input, layers, Arabic and right-to-left, browser speed, wording, and what browsers can do now |
| [engineering](skills/hashiya/engineering) | Changing existing code, design, async, reliability, data, APIs, security, testing, performance, operations, simulation, and features built on models |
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

In December 2026, one strong model did four tasks twice, once with Hashiya and once with nothing. Each result was marked against a checklist written beforehand.

| Task | With | Without |
|---|---|---|
| An orders page in Arabic and English | 20 of 20 | 19 of 20 |
| An ordering service with payments | 17 of 19 | 16 of 19 |
| A race in a search box, plus keyboard use | 17 of 19 | 15 of 19 |
| A review of code with 39 planted problems | 39 of 39 | 38 of 39 |

So a strong model already knows most of this, and the gain is small: a column that aligns in Arabic too, a "no match" message, Escape, the result count read aloud, random waits between retries. It cost about a quarter more tokens. One run per task, with a checklist by the author of the rules, is a hint and not proof. The gaps those runs found are now in the files.

## The name

Hashiya, حاشية, is Arabic for a margin and for the notes scholars wrote in it. The text stayed in the centre of the page, and corrections gathered around it, often at a slant.

## Change something

Each file is plain Markdown. [AGENTS.md](AGENTS.md) has the few rules for editing, for people and agents alike.
