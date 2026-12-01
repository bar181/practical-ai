**20 comments read. 1 needs action today. The biggest theme: Slower since 1.3, and slow on big folders (3 of 20, 15%).**

## Act today

| Comment | Their words | Why today | Suggested move |
| --- | --- | --- | --- |
| C5 | "With --verbose the tool prints my API key in plain text. Our CI uploads these logs to a public page." | Privacy and security: an API key is printed in plain text and the reporter's CI publishes these logs on a public page | A maintainer reads this today: mask keys in --verbose and suggest the reporter rotates the key |

## What people are saying

| Theme | How many | Mood | In their words | Next step |
| --- | --- | --- | --- | --- |
| Slower since 1.3, and slow on big folders | `████████████████████` 3 (15%) | unhappy | "Same job went from 40s to 3 minutes after upgrading. Rolled back to 1.2." (C8) "Scanning a folder with 40k files takes over 6 minutes." (C3) | Profile 1.3 against 1.2 on a large folder |
| The docs are wrong or missing something | `████████████████████` 3 (15%) | unhappy | "The README example uses --out but the flag is --output. Copy-paste fails." (C4) "Where does the config file live? Couldn't find it in the docs." (C10) | Fix the README flag and document config location |
| Please add JSON output (and YAML) | `████████████████████` 3 (15%) | asking | "Would love --format json for piping into jq." (C7) "+1 for JSON output, CSV is awkward for nested data." (C12) | Scope --format json for the next release |
| Saves time, clean and readable | `████████████████████` 3 (15%) | happy | "The --format csv option saved me an hour this week. Thank you!" (C2) "the colour output is really readable" (C15) | Keep CSV export and colour output unchanged |
| Can't install or get it running | `█████████████` 2 (10%) | unhappy | "pip install works but running the command says 'not recognized'." (C1) "Need an offline install option." (C13) | Add install troubleshooting and an offline option |
| Breaks on Windows | `█████████████` 2 (10%) | unhappy | "Paths with spaces break on Windows unless I quote them twice." (C6) "In cmd.exe I see escape codes instead of colours." (C17) | Add Windows to the test matrix |
| Crashes on unusual files | `█████████████` 2 (10%) | unhappy | "Traceback IndexError when a file is 0 bytes." (C11) "Infinite loop and then RecursionError on a folder with a symlink to its parent." (C19) | Add tests for empty files and symlink loops |
| API key printed in the verbose log | `███████` 1 (5%) | unhappy | "With --verbose the tool prints my API key in plain text." (C5) | Mask secrets in --verbose output |
| Other | 1 (5%) | | See the list below | |

## Keep doing

The output options save people time: "The --format csv option saved me an hour this week." (C2)

## Worth watching

One commercial user's legal team is asking about the licence: "Is the MIT licence fine for use inside a commercial product?" (C20). A short licence note in the README may answer the next one.

## Every comment, sorted

- **Slower since 1.3, and slow on big folders (3):** C3, C8, C14
- **The docs are wrong or missing something (3):** C4, C10, C14, C16
- **Please add JSON output (and YAML) (3):** C7, C12, C18
- **Saves time, clean and readable (3):** C2, C9, C15
- **Can't install or get it running (2):** C1, C13
- **Breaks on Windows (2):** C6, C17
- **Crashes on unusual files (2):** C11, C19
- **API key printed in the verbose log (1):** C5
- **Other (1):** C20

Tally: 3 + 3 + 3 + 3 + 2 + 2 + 2 + 1 + 1 = 20. Every comment counted once, under its main theme.

## Notes

- Invented data: 20 invented GitHub issues for an invented command-line tool. No real project or person.
- How the comments were split: one comment per issue, the issue body only (`--column body`), C1 to C20 in file order (C1 is issue 101, C20 is issue 120). Issue titles were not read as comments.
- Theme sizes: four themes tie at 3 comments; the headline names the first of them. No theme stands out by size.
- C5 has its own one-comment theme because the skill says an urgent comment goes to its own theme when nothing fits. The checker's urgent words did not match it ("API key", "public page"), so it is in Act today by judgement.
- C20 (a licence question from a user's legal team) was not treated as urgent: it is a question, not legal action against the project. It sits in Other and in Worth watching.
- C8 says the reporter rolled back to 1.2. That was read as a performance complaint, not someone leaving.
- Check the quotes against the issues before you use them in public. Nothing here has been sent or posted.
