# Software engineering

**Open for:** scoping a change, finding the actual entry point, picking tooling, or deciding whether to build a utility.

**Know first:** [Acceptance criteria](../topics/working-in-a-project.md#acceptance-criteria) · [Entry points and contracts](../topics/working-in-a-project.md#entry-points-and-contracts) · [Small changes](../topics/working-in-a-project.md#small-reversible-changes) · [Dependency fit](../topics/working-in-a-project.md#dependency-fit).

**Agent:** Find the real entry point and a nearby working example. Check for a host equivalent and a standard library option before adding a package. Preserve existing contracts and user changes; verify through a real caller.

## Conventions and decisions

| Open | Reach for it when |
| --- | --- |
| [Google Engineering Practices](https://google.github.io/eng-practices/) | You need review conventions and criteria for a reviewable change. |
| [ADR repository](https://adr.github.io/) | A costly decision needs a record of context, options, and consequences. |
| [C4 model](https://c4model.com/) | You need diagrams at the right level of detail for the audience. |
| [Semantic Versioning](https://semver.org/) | A published contract needs release signals; define the public API first. |
| [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) | Users need an account of meaningful changes, not a git log dump. |
| [Choose a License](https://choosealicense.com/) | You need to understand common open-source licensing choices before publishing. |

## Use before building

| Open | Reach for it when |
| --- | --- |
| [MDN Web APIs](https://developer.mozilla.org/en-US/docs/Web/API) | Checking what the browser provides before adding client code. |
| [Node.js API reference](https://nodejs.org/api/) | Checking built-in streams, files, URLs, crypto, or process behavior. |
| [Python standard library](https://docs.python.org/3/library/) | Looking for a maintained implementation for common Python tasks. |
| [Can I Use](https://caniuse.com/) | Checking browser support against the project's real support policy. |
| [npm ci](https://docs.npmjs.com/cli/commands/npm-ci) | Installing an npm project from its lockfile without rewriting it. |
| [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) | Separating Python dependency resolution from repeatable installation. |
| [EditorConfig](https://editorconfig.org/) | Sharing basic whitespace conventions across editors. |
| [Prettier](https://prettier.io/docs/) | Formatting supported files consistently without inventing style rules. |
| [ripgrep guide](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md) | Finding code, with explicit control of ignores and search scope. |
