# Model features and agent instructions

Building with language models, and writing instructions for coding agents.

### Start with one call

Then a fixed sequence of steps in code. Let the model choose its own steps only when you cannot list them beforehand, and give it a limit on turns, time and money.

> **Should.** [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

### Treat model output as input from a stranger

Ask for a schema, validate it, and handle refusal, cut-off text and valid-looking nonsense. Never put it into SQL, a shell, HTML or a permission check without the usual protection.

> **Must.** [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)
> **Check:** feed your parser an empty reply, half a JSON object and an unknown enum value.

### A value read from a document is a claim

- Ask for each value **as written**, and turn it into a number or date in code. `1.234,56`, `1,234.567` and `١٬٢٣٤٫٥٦٧` are all real, and `03/04/2026` is two different days.
- A value that is not there stays empty and goes to a person. A default currency, a due date in 30 days or "probably March" looks exactly like a fact later on.
- Check it against the document: the text occurs in it, and the lines add up to the total.
- Keep the original, the model's answer and which version of the prompt read it, so that somebody can explain the record next year.

> **Must** where the value becomes a record.
> **Check:** give it an invoice with no currency and no due date. Both reach a person, empty.

### Do not combine three things

Private data, content from outside, and a way to send things out. With all three, a sentence in an email or web page can make the agent leak the data. Remove one, or have a person confirm the sending step. Filters that catch most attacks are not enough.

> **Must.** [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)

### What it may do is written in code, not in the prompt

"Only refund damaged goods" in a prompt is a wish. The tool itself checks the order, the owner, the amount and the reason, and it knows which facts came from your database and which are only the sender's claim.

- A claim that costs money ("it arrived broken") needs evidence, or a person who says yes.
- Set limits per item, per person **and** for the whole day. One trick that works will be tried a thousand times.
- Give a switch that turns the acting off and leaves the reading on.

> **Must** for money, access, deletion and anything sent to a person.
> **Check:** ask politely for a refund on an order that arrived fine. Then ask fifty times from fifty addresses.

### Record each act before going on

The model can fail **after** the refund went through. Save every tool call and its result as it happens, so that the next attempt knows what was done and tells the person, instead of starting again or handing over an empty story.

> **Must.** The same rules as other [jobs](jobs.md).
> **Check:** make the model call fail straight after a tool succeeded, then run it again.

### Messages come as conversations, twice, and from robots

- Give it the earlier messages. "10482" makes sense only after "what is your order number?".
- The same message arrives twice. Remember its ID and answer once.
- Do not answer automatic mail: any `Auto-Submitted` value other than `no`, an empty return path, mailing lists. Mark your own replies `Auto-Submitted: auto-replied`, or two robots talk all night.
- Say that something was attached, even when it cannot be read.
- Say that a program is answering, and how to reach a person.

> **Must.** [RFC 3834, sections 2 and 3.1.7](https://www.rfc-editor.org/rfc/rfc3834)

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
