# Tool name: [Level 3 title]

> [Level 3 line: what an engineer can build with it.]

- **For:** [Level 3 audience].
- **You need:** [the agent, the runtime, any key].
- **Tested:** [what was installed or run, by whom, and what was not].

<!-- Level 3 must give engineering value beyond the Level 2 instructions: a skill, components,
     templates, scripts, an API or a server, and an output contract a program can check. Add a
     server or a plugin only where it removes recurring work. Delete this comment. -->

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`skills/tool-name/SKILL.md`](../skills/tool-name/SKILL.md) | [The procedure, installable as a plugin] |

## Install the skill

In Claude Code, inside a session:

```claude-code
/plugin marketplace add bar181/practical-ai
/plugin install tool-name@practical-ai
```

In any agent that reads skill folders, copy [`skills/tool-name/`](../skills/tool-name/) into its skills folder.

## The output contract

[What every run returns, as in AGENTS.md.]

---

**Tool name guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · Level 3, engineers ·
[Back to the README](../README.md)
