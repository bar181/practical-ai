# Tool name: [Level 3 title]

> [Level 3 line: what an engineer can build with it.]

- **For:** [Level 3 audience].
- **You need:** [the agent, the runtime, any key].
- **Tested:** [what was installed or run, by whom, and what was not].

<!-- Level 3 is for developers and coding agents. It gives modular parts that work alone, beyond the
     Level 2 instructions: a portable skill, scripts with exact behaviour, components, reference
     implementations and a contract a program can check. A plugin or a server is an optional way to
     distribute or connect them. Delete this comment. -->

## What you get

| Part | Where | What it gives you |
| --- | --- | --- |
| Agent skill | [`skills/tool-name/SKILL.md`](../skills/tool-name/SKILL.md) | [The procedure, portable to any agent that reads skills] |
| [A script with exact behaviour] | [`skills/tool-name/scripts/`](../skills/tool-name/) | [What it checks or converts, and how to call it] |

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
