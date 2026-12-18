# momoReferences

**What to know, what to do, and how to tell it worked.**

A field guide for humans and AI agents building software, interfaces, and documentation. Each concept pairs a plain-language explanation with an action, an observable check, and a path to upstream reading. No setup required: open a question below and start there.

[Browse topics](#find-a-concept) · [Use with an agent](#use-with-an-agent) · [Contribute](#add-a-resource) · [Version](VERSION)

## Find a concept

| Topic | Start with one of these questions |
| --- | --- |
| [Working in a project](topics/working-in-a-project.md) | [What counts as done?](topics/working-in-a-project.md#acceptance-criteria) · [Where does this behavior start?](topics/working-in-a-project.md#entry-points-and-contracts) · [Should I add a dependency?](topics/working-in-a-project.md#dependency-fit) |
| [Design and writing craft](topics/design-and-writing.md) | [What should people notice first?](topics/design-and-writing.md#visual-hierarchy) · [What happens besides success?](topics/design-and-writing.md#interaction-states) · [Is this a tutorial or a reference?](topics/design-and-writing.md#documentation-by-reader-need) |
| [Web interfaces](topics/web-interfaces.md) | [Can I use a native control?](topics/web-interfaces.md#native-controls) · [Can people see keyboard focus?](topics/web-interfaces.md#visible-focus) · [Will it work in Arabic and RTL?](topics/web-interfaces.md#direction-and-localization) |
| [Data and APIs](topics/data-and-apis.md) | [Can I retry this write?](topics/data-and-apis.md#idempotency-and-retries) · [What must commit together?](topics/data-and-apis.md#transactions) · [Will old clients still work?](topics/data-and-apis.md#compatible-api-changes) |
| [Testing and debugging](topics/testing-and-debugging.md) | [Can I reproduce it?](topics/testing-and-debugging.md#reproduction) · [Which test buys confidence?](topics/testing-and-debugging.md#test-boundaries) · [Where did it actually get slower?](topics/testing-and-debugging.md#performance-baselines) |
| [Security and privacy](topics/security-and-privacy.md) | [Who can see or change this?](topics/security-and-privacy.md#authorization) · [Do we need to collect this?](topics/security-and-privacy.md#data-minimization) · [Could a secret escape?](topics/security-and-privacy.md#secrets) |
| [Delivery and operations](topics/delivery-and-operations.md) | [How do I ship safely?](topics/delivery-and-operations.md#reversible-rollouts) · [How do I change live data?](topics/delivery-and-operations.md#compatible-migrations) · [Can a backup be restored?](topics/delivery-and-operations.md#restore-confidence) |
| [Working with AI agents](topics/ai-agents.md) | [What belongs in agent instructions?](topics/ai-agents.md#context-pointers) · [Should I trust this skill?](topics/ai-agents.md#agent-skills) · [Did the agent actually get better?](topics/ai-agents.md#agent-evaluations) |

## Use with an agent

Link the relevant section directly or start at [AGENTS.md](AGENTS.md). For example:

> Read the “Idempotency and retries” entry. Check our endpoint’s actual contract before proposing a change. Tell me how you’d verify it and what you couldn’t confirm.

**Read the label before relying on a source.** A **standard** or **spec** states requirements or a contract; a **guide** explains an approach; an **example** shows one implementation; a **lead** still needs review. Check the applicable version and the target project’s constraints before adopting advice.

## Add a resource

1. **Put it where the question lives.** Add a direct upstream link under the closest concept. Label it and say which question it answers and what limitation matters. Include a version or revision when it changes the advice. Update matching entries rather than duplicating them.
2. **Save uncertain links as leads.** Add a `Leads` section to the closest topic, or use the inbox below. Say what to check. Once reviewed, promote the link under its concept or drop it if it adds nothing.
3. **Add a concept if it changes a decision.** Use `## Concept`, a plain-language explanation, an **Agent:** note with an action and an observable check, and source links. Add a topic and index row only if the existing topics don’t fit.

### Leads without a home

Use `- **Lead** — [Title](URL): why it might matter; what to check.` Move the lead into a topic once its use is clear.

## Versioning

[`VERSION`](VERSION) holds the current library revision. Each repository update advances the minor number once, such as `1.1` → `1.2`; it keeps counting past `1.9` to `1.10`. This is a content revision, not Semantic Versioning. For a published snapshot, use a matching Git tag such as `v1.2`.
