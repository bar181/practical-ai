# base: files with public addresses

Prompts in use, guides and other websites link to these files by their full address on GitHub. So
this folder never moves and its files keep their names, even when the rest of the project changes.

| File | What it is |
| --- | --- |
| [`INSTANT.md`](INSTANT.md) | Level 1: the file the try-it prompt links to. One job, done boldly: redesign an artifact already in the chat and keep everything in it. Generated from [`_build/instant.md`](../_build/instant.md) and the instant kit in the skill |
| [`ASSISTANT.md`](ASSISTANT.md) | Level 2: standing instructions for an AI assistant, under 4,000 characters. Natural-language commands for creating, enhancing, updating, branding and writing |
| [`AI-INSTRUCTIONS.md`](AI-INSTRUCTIONS.md) | The whole method in one file: recipes, voices, looks, effects and checks. An assistant reads it as a file or knowledge; earlier prompts link to it. Generated from [`_build/ai-instructions.md`](../_build/ai-instructions.md) |
| [`examples/`](examples/) | The worked examples: each prompt, its invented sample notes and the finished page |
| [`TEACH-IN-30-MINUTES.md`](TEACH-IN-30-MINUTES.md) | A lesson plan for teaching the tool to a group |

Level 3, for coding agents and developers, is the skill in [`../skills/artifact-studio/`](../skills/artifact-studio/), with its checkers in `scripts/`.
