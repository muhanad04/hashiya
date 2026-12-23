# Changing existing code

How to work inside someone else's project without leaving a mess. Applies to every task that edits code.

### Read before writing

Find where the behaviour really starts: the route, the job, the button. Follow it to the data. Look at how the nearest similar feature is done, and at who else calls what you are about to change.

> **Must.**
> **Check:** you can name the entry point, one existing example and every caller.

### Use what is already there

In this order: something in the project, the language or browser, a library already installed, a new library, your own code. Say which you picked if the choice is not obvious. Common needs are listed in [libraries](../libraries.md).

> **Must.**
> **Check:** search the project for the verb you are about to write (`format`, `debounce`, `retry`, `parse`) before adding one.

### Match the house style

Names, file layout, error handling, test style and formatting follow the project, even where you would choose differently. A second way of doing one thing costs more than a slightly worse first way.

> **Must.**

### One purpose per change

Keep refactoring, formatting and feature work apart. About 100 changed lines is comfortable to review and 1,000 is usually too many. Leave unrelated problems alone and mention them.

> **Should.** [Google: Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html)
> **Check:** read the final diff file by file. Every hunk serves the request.

### Find out why before removing

Odd code often holds a fix for something you cannot see. Look at `git blame`, the linked issue and the tests. If nothing explains it, remove it in its own commit so that it is easy to bring back.

> **Must.** Known as Chesterton's fence.

### Changing something others depend on

Add the new form beside the old, move callers over, then remove the old one. Assume that someone relies on every visible detail: order, timing, error text, blank values.

> **Must** for public interfaces. [Parallel change](https://martinfowler.com/bliki/ParallelChange.html), [Hyrum's law](https://www.hyrumslaw.com/)

### Before adding a dependency

Released in the last year, a licence you can use, no open critical advisory, a sane number of its own dependencies, the exact right name, and small enough for where it runs. Pin it through the lockfile. Name each new one in your report, with what it replaced. Do not install a package only because a model or a web page named it: made-up names get registered by attackers.

> **Must.** [OpenSSF: Evaluating open source](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software)

### Fix causes

Reproduce the bug first, and make it a failing test when you can. If you have changed two things and it works, find out which one mattered. A retry, a longer timeout or an empty `catch` is not a fix.

> **Must.**
> **Check:** the test fails without your change and passes with it.

### Comments say why

The code says what. Write down the reason, the constraint, the link to the bug. Delete comments that describe the edit you just made.

> **Should.**

### Finish by running it

Build, lint, type check and tests pass, and you have used the change the way a person or caller would. Report what you ran, what you could not run, and what a revert would not undo, such as a migration or a sent email.

> **Must.**
