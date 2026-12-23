# Model features and agent instructions

Building with language models, and writing instructions for coding agents.

### Start with one call

Then a fixed sequence of steps in code. Let the model choose its own steps only when you cannot list them beforehand, and give it a limit on turns, time and money.

> **Should.** [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

### Treat model output as input from a stranger

Ask for a schema, validate it, and handle refusal, cut-off text and valid-looking nonsense. Never put it into SQL, a shell, HTML or a permission check without the usual protection.

> **Must.** [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)
> **Check:** feed your parser an empty reply, half a JSON object and an unknown enum value.

### Do not combine three things

Private data, content from outside, and a way to send things out. With all three, a sentence in an email or web page can make the agent leak the data. Remove one, or have a person confirm the sending step. Filters that catch most attacks are not enough.

> **Must.** [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)

### Tools are an interface for a reader who has only the description

A few that match real tasks, clear names, `user_id` rather than `user`, short results, and errors that say how to call it correctly. Enforce permission in the tool, not in the prompt.

> **Should.** [Writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents). Protocol: [MCP](https://modelcontextprotocol.io/specification/latest)

### Test on real failures

Begin with 20 to 50 cases taken from things that went wrong. Judge the final state, not the path or the tone. Run each several times, since one pass proves little. Keep cases that should be refused.

> **Must** before changing a prompt or model in production. [Demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

### Show the person what is going on

Stream, allow Stop, keep what they typed, show sources, mark uncertainty, and ask before anything that cannot be undone. See [states](../interface/states.md).

> **Should.**

### Instructions for coding agents: only what they cannot see

Commands that are not obvious, conventions that differ from the usual, and things that must not be touched. Leave out the project overview and what the linter already enforces.

> **Should.** One study of `AGENTS.md` files found no general gain in success and over 20% more cost, with agents following unusual conventions well: [arXiv 2602.11988](https://arxiv.org/abs/2602.11988)

### Where instructions live

- `AGENTS.md` at the root: read by Codex, Cursor, Copilot, Gemini CLI, and by Claude Code when there is no `CLAUDE.md`. The nearest file wins.
- A skill, `SKILL.md` with a name and a description: only the description is loaded until it is needed. Keep the body under 500 lines and link one level deep.
- A check in CI or a hook for anything that must always hold. An instruction can be forgotten and a check cannot.

> **Should.** [AGENTS.md](https://agents.md/), [Agent Skills](https://agentskills.io/specification)
> **Check:** try one task that should trigger it and one that should not.
