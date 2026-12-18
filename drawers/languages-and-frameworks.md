# Languages and framework watchlist

**Open for:** evaluating a newer runtime, reactive web framework, typed configuration language, or formal verification tool before committing to it.

**Know first:** [Maturity and migration](../topics/adopting-tools.md#maturity-and-migration) · [Proof boundaries](../topics/adopting-tools.md#proof-boundaries) · [Dependency fit](../topics/working-in-a-project.md#dependency-fit).

**Agent:** Check the current release channel and support policy. Separate maintained releases from research prototypes. If a candidate earns a trial, isolate it, pin the toolchain, implement the hardest integration, and keep a way back to the baseline. An entry here is a comparison candidate, not a default stack.

## Experimental languages and verification

| Open | Reach for it when |
| --- | --- |
| [Anthropic Rattle](https://github.com/anthropics/rattle) | Studying a Rust-like, dependently typed language with verified x86-64 Linux backends. Research preview: not maintained or security-audited; upstream rules out production and untrusted code. |
| [Koka](https://koka-lang.github.io/koka/doc/index.html) | Exploring typed effects and handlers rather than inventing an effect system. |
| [Mojo](https://mojolang.org/docs/) | Prototyping performance-oriented kernels; check supported platforms, interoperability, and current language status. |
| [MoonBit](https://docs.moonbitlang.com/en/latest/) | Evaluating a WebAssembly-oriented toolchain; this is nightly documentation, so match examples to your pinned compiler. |
| [Grain](https://grain-lang.org/docs/intro) | Exploring a typed functional language that targets WebAssembly; validate host interop first. |
| [Dafny](https://dafny.org/) | Expressing preconditions, postconditions, and invariants for machine-checked programs. |
| [Lean](https://lean-lang.org/) | Mechanizing mathematical or software properties; a proved theorem only covers its formal model and assumptions. |
| [TLA+](https://lamport.azurewebsites.net/tla/tla.html) | Modeling state transitions and checking distributed-system invariants before writing implementation code. |
| [Alloy](https://alloytools.org/) | Finding counterexamples in a bounded relational model; document the analyzed scope. |

## Systems, configuration, and runtimes

| Open | Reach for it when |
| --- | --- |
| [Zig](https://ziglang.org/learn/) | Trying explicit allocation, systems programming, or C interop; pin the toolchain and verify API compatibility. |
| [Odin](https://odin-lang.org/docs/) | Comparing a data-oriented systems language for tooling or graphics workloads. |
| [Gleam](https://gleam.run/) | Evaluating typed functional programming on the BEAM or JavaScript; compare library and interop needs. |
| [Pkl](https://pkl-lang.org/) | Generating typed configuration and validating constraints; check fit with existing config consumers. |
| [CUE](https://cuelang.org/docs/) | Unifying schema, validation, and data constraints without a separate ad hoc generator. |
| [WebAssembly Component Model](https://component-model.bytecodealliance.org/) | Comparing portable typed interfaces across languages; verify support in your chosen runtime. |
| [Deno](https://docs.deno.com/runtime/) | Comparing a runtime with integrated tooling and explicit permissions; test Node ecosystem dependencies. |
| [Bun](https://bun.com/docs) | Comparing install, test, or runtime performance; measure your workload and check Node compatibility. |

## Web frameworks and reactive models

| Open | Reach for it when |
| --- | --- |
| [Solid 2](https://github.com/solidjs/solid/releases/tag/solid-js%402.0.5) | Evaluating the released 2.x line and its fine-grained reactive model; verify 2.x APIs and library support instead of assuming 1.x examples apply. |
| [Svelte 5 migration guide](https://svelte.dev/docs/svelte/v5-migration-guide) | Comparing compiler-backed UI and runes, or estimating migration effort in a Svelte project. |
| [Qwik](https://qwik.dev/docs/) | Evaluating resumability for a page; measure the shipped experience before switching architecture. |
| [Leptos](https://book.leptos.dev/) | Trying reactive full-stack Rust UI; check Wasm size, SSR, and deployment constraints. |
| [Astro](https://docs.astro.build/) | Building content-first pages and selectively hydrating interactive islands. |
| [Fresh](https://usefresh.dev/) | Comparing a Deno-first web framework and islands architecture. |
| [Hono](https://hono.dev/docs/) | Using a small web framework across runtimes; confirm target adapter behavior. |
| [htmx](https://htmx.org/docs/) | Returning HTML fragments for server-driven interactions without adding a client app. |
| [TanStack Start](https://tanstack.com/start/latest) | Evaluating a router-centered full-stack approach; verify the selected adapter and release channel. |
