# momoReferences

**Look in the right drawer before you build it yourself.**

A Markdown reference cabinet for people and AI agents. Each drawer puts the concepts, conventions, tools, and examples for one field in reach. The catalog tells you *when* to open each source; deeper notes are optional. No setup, installs, or generated site.

[Browse drawers](#find-a-concept) · [Use with an agent](#use-with-an-agent) · [Contribute](#add-a-resource) · [Version](VERSION)

## Find a concept

| Open one drawer | Look here for |
| --- | --- |
| [Web design and UI](drawers/web-design.md) | [Design critique and Unslop](drawers/web-design.md#design-direction-and-critique) · [CSS](drawers/web-design.md#css-layout-and-tokens) · [UI kits](drawers/web-design.md#component-kits-and-primitives) · [Motion](drawers/web-design.md#motion-and-interaction) · [Accessibility](drawers/web-design.md#accessibility-and-browser-checks) |
| [Graphics and media](drawers/graphics-and-media.md) | Fonts, icons, charts, 3D, image optimization, and video |
| [Software engineering](drawers/software-engineering.md) | Project entry points, conventions, standard libraries, tooling, and dependency choices |
| [Data and APIs](drawers/data-and-apis.md) | Schemas, API standards, storage, validation, and retries |
| [Testing, debugging, and performance](drawers/testing-and-performance.md) | Reproduction, test tools, profiling, and measurement |
| [Security and privacy](drawers/security-and-privacy.md) | Authorization, identity, credentials, privacy, and supply chain |
| [Delivery and operations](drawers/delivery-and-operations.md) | CI, hosting, deployments, observability, and recovery |
| [Writing and content design](drawers/writing-and-content.md) | Docs, plain language, editorial conventions, and content tools |
| [AI agents and automation](drawers/ai-agents.md) | Skills, MCP, prompt and workflow design, tooling, and evals |

## Use with an agent

Point to the closest drawer or shelf, not the entire repository. For example:

> Use the [component kits shelf](drawers/web-design.md#component-kits-and-primitives) before adding a combobox. Check our existing components and third-party options. Recommend the smallest fit and say how you'll verify it with a keyboard.

Read the drawer's **Know first** topics only where they answer a live question. Then open the smallest useful set of upstream links. Search the catalog without loading every drawer: `rg -in 'motion|reduced' drawers/`. For a long drawer, use `rg -n '^## ' drawers/web-design.md` to find the shelf headings before reading a section.

A standard defines a contract; a kit, example, or opinionated skill is a candidate, not a requirement. Prefer the target project's implementation, then a native or standard option, then a maintained package. Check compatibility, rights, and real behavior before deciding.

## Add a resource

1. **Choose the owning drawer and shelf.** Add a direct upstream link and one sentence about when to open it or what limitation matters. Search existing drawers first; link across drawers instead of adding a duplicate catalog row.
2. **Keep concepts near the catalog.** Add them to the drawer's **Know first** line if they help choose a resource. Put longer explanations and observable checks in a linked `topics/` section only when a short pointer isn't enough.
3. **Mark uncertain resources as leads.** Leave them at the end of the relevant drawer under `Leads` with what to check. Move them to a shelf once reviewed. Link reachability alone doesn't prove usefulness or safety.

## Versioning

[`VERSION`](VERSION) holds the current library revision. Each repository update advances the minor number once (`1.2` → `1.3`, `1.9` → `1.10`). This is a content revision, not Semantic Versioning. Published snapshots can carry a matching Git tag such as `v1.3`.
