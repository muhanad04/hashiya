# Working with AI agents

[Topic index](../README.md#find-a-concept)

## Context pointers

A context pointer says when to open a deeper reference. It keeps local conventions available without loading a handbook for every task.

**Agent:** Put rules needed on most tasks in the root instructions. For specialist work, name the trigger and link the exact section. Try a relevant task and an unrelated task; check that the needed reference is easy to find without instructing both tasks to load it.

- **Guide** — [AGENTS.md](https://agents.md/): a convention for repository instructions; confirm your host's discovery and precedence rules.

## Agent skills

A skill packages instructions and optional supporting files for a particular task. Its discovery metadata helps a compatible host decide when to load it; that metadata doesn't make it trustworthy or grant permissions.

**Agent:** Read third-party skills as references first. Check the trigger, instructions, and any scripts or tool requests before recommending installation. If adoption is authorized, use one task that should trigger it and one neighboring task that shouldn't to check its scope.

- **Spec** — [Agent Skills specification](https://agentskills.io/specification): package layout and metadata; confirm which features your host actually supports.

## Tool access

Tools let an agent act on external systems. MCP is one protocol for exposing tools and other context; visibility of a tool isn't authorization to call it.

**Agent:** Identify what data leaves the project and what state a call can change. Use the narrowest permission that fits and get approval for consequential actions when required. In an authorized test, verify the intended call works and that a call outside the granted scope is denied by the access control, not just discouraged in a prompt.

- **Spec** — [Model Context Protocol](https://modelcontextprotocol.io/specification/): protocol capabilities and authorization guidance; use the revision supported by the client and server.

## Agent evaluations

An eval checks an agent on a defined task against observable criteria. A good-looking answer can still hide a wrong tool call or an unintended change.

**Agent:** Write the expected result and forbidden side effects before changing the agent. Compare old and new behavior on a representative task and a failure case. Score actual outcomes, including tool calls or state changes when relevant, not just the final prose.

- **Guide** — [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): tasks, graders, and trials; adapt the examples to the agent's tools and risk.

## Evidence and uncertainty

A tool result is evidence of what it observed, not proof of everything the agent concludes. Reading code doesn't prove it ran, and a green test doesn't prove the untested deployment path works.

**Agent:** Separate what you observed, what you infer, and what remains unknown. At handoff, report the commands or sources backing consequential claims and name the important check you couldn't run. If sources disagree, tie the conclusion to the relevant version or say which fact is unresolved.

- **Guide** — [Google Technical Writing: Clear sentences](https://developers.google.com/tech-writing/one/clear-sentences): concrete subjects and verbs help state exactly what was observed; clarity alone is not evidence.
