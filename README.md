<p align="center">
  <img src="site/cabinet.svg" alt="momoReferences — The Reference Cabinet" width="960">
</p>

<h1 align="center">momoReferences</h1>

<p align="center"><strong>A field library for people and AI agents who would rather reuse the right thing than rebuild it.</strong></p>

<p align="center">
  <a href="https://muhanad04.github.io/momoReference/"><strong>Open the live library</strong></a> ·
  <a href="#find-a-concept">Browse drawers</a> ·
  <a href="#use-with-an-agent">Agent quick start</a> ·
  <a href="#add-a-resource">Contribute</a>
</p>

## Find a concept

A **drawer** is one field. A **shelf** is one kind of decision. Each resource says when to open it; deeper concept notes stay optional.

### Design and craft

| Drawer | Start here |
| --- | --- |
| [Web design and UI](drawers/web-design.md) | [Critique](drawers/web-design.md#design-direction-and-critique) · [CSS](drawers/web-design.md#css-layout-and-tokens) · [UI kits](drawers/web-design.md#component-kits-and-primitives) · [Motion](drawers/web-design.md#motion-and-interaction) · [Accessibility](drawers/web-design.md#accessibility-and-browser-checks) |
| [Graphics and media](drawers/graphics-and-media.md) | [Assets and export](drawers/graphics-and-media.md#assets-and-export) · [3D and charts](drawers/graphics-and-media.md#data-graphics-and-3d) · [Video](drawers/graphics-and-media.md#motion-graphics-and-video) |
| [Product and research](drawers/product-and-research.md) | [Discovery](drawers/product-and-research.md#discovery-and-decisions) · [Prototyping and experiments](drawers/product-and-research.md#prototyping-and-measurement) |
| [Writing and content](drawers/writing-and-content.md) | [Style guides](drawers/writing-and-content.md#style-and-conventions) · [Documentation tools](drawers/writing-and-content.md#tools) |

### Build and verify

| Drawer | Start here |
| --- | --- |
| [Software engineering](drawers/software-engineering.md) | [Conventions](drawers/software-engineering.md#language-and-repository-conventions) · [NASA and high assurance](drawers/software-engineering.md#safety-critical-and-high-assurance-engineering) · [System design](drawers/software-engineering.md#system-design-and-architecture) · [Reuse](drawers/software-engineering.md#use-before-building) |
| [Languages and framework watchlist](drawers/languages-and-frameworks.md) | [Rattle and verification](drawers/languages-and-frameworks.md#experimental-languages-and-verification) · [Systems and runtimes](drawers/languages-and-frameworks.md#systems-configuration-and-runtimes) · [Solid 2 and web frameworks](drawers/languages-and-frameworks.md#web-frameworks-and-reactive-models) |
| [Mobile and desktop](drawers/mobile-and-desktop.md) | [Platform conventions](drawers/mobile-and-desktop.md#platform-conventions) · [Cross-platform stacks](drawers/mobile-and-desktop.md#cross-platform-and-packaging) |
| [Data and APIs](drawers/data-and-apis.md) | [Standards](drawers/data-and-apis.md#standards-and-conventions) · [Storage, parsers, and validation](drawers/data-and-apis.md#use-before-building) |
| [Testing and performance](drawers/testing-and-performance.md) | [Test tools](drawers/testing-and-performance.md#test-design-and-tooling) · [Profiling and debugging](drawers/testing-and-performance.md#measure-and-debug) · [Efficiency budgets](drawers/testing-and-performance.md#efficiency-and-regression-budgets) |

### Operate and automate

| Drawer | Start here |
| --- | --- |
| [Security and privacy](drawers/security-and-privacy.md) | [Requirements](drawers/security-and-privacy.md#requirements-and-design) · [Defensive tools](drawers/security-and-privacy.md#defensive-tooling) |
| [Delivery and operations](drawers/delivery-and-operations.md) | [Build and release](drawers/delivery-and-operations.md#build-and-release) · [Observability and recovery](drawers/delivery-and-operations.md#observe-and-recover) |
| [AI agents and automation](drawers/ai-agents.md) | [Instructions and protocols](drawers/ai-agents.md#formats-and-guidelines) · [Tools, catalogs, and evals](drawers/ai-agents.md#tools-and-catalogs) |

## Use with an agent

> Open the [UI kits shelf](drawers/web-design.md#component-kits-and-primitives) before building a combobox. Check what we already use, recommend the smallest fit, and say how you'll verify keyboard behavior.

**Open one drawer, scan one shelf, and verify upstream.** Prefer the target project's existing solution, then native capabilities, then a maintained dependency. A catalog entry is not approval to install a skill or copy an asset. For local search, try `rg -in 'motion|reduced' drawers/`. For automation, use the **JSON** link on a Pages drawer to fetch just that field, or the [full catalog](https://muhanad04.github.io/momoReference/catalog.json).

## Add a resource

1. **Choose the owning drawer and shelf.** Add `| [Title](https://source) | When to open it, plus any important caveat. |`. Search the catalog first; link to another drawer instead of duplicating its row.
2. **Keep concepts close.** Add a **Know first** link to an explanation in `topics/` when it helps decide what to use. Include what the concept means, what an agent should do, and how to verify it.
3. **Keep leads separate.** Put uncertain links in a trailing `## Leads` section with what to check. Leads stay on GitHub and aren't published as catalog entries.
4. **Preview the catalog.** Run `python tools/build_library.py`, then `python -m http.server 8000 --bind 127.0.0.1 --directory _site`. Open [localhost:8000](http://127.0.0.1:8000). `_site/` is generated, not edited or committed.

## Publishing and versions

[GitHub Actions](.github/workflows/pages.yml) validates the drawers on pull requests and rebuilds the [Pages library](https://muhanad04.github.io/momoReference/) on pushes to `main`. Search runs in the browser; the site has no backend or separate database.

[`VERSION`](VERSION) is the content revision. Advance the minor number once per repository update (from `1.7` to `1.8`, or `1.9` to `1.10`); publish a matching Git tag for a snapshot. See [AGENTS.md](AGENTS.md) for agent instructions.
