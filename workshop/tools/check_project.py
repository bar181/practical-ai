"""check_project.py PROJECT_FOLDER: does this folder follow the repository's layout?

The showcase layout, used by everything in projects/. base/ is enough to try the tool.
  README.md        a landing page: the value, examples, a "Get started" section and a Status section
  AGENTS.md        instructions for AI agents
  CLAUDE.md        points Claude Code at AGENTS.md
  LICENSE
  base/            the few files a beginner needs: six things at most, counting an optional template/ folder to copy and an optional examples/ folder of worked examples (a file, or a folder for a complete tool)
  guides/          optional. How to use it, by who you are: 1-quick-start.md, and where they apply 2-business.md
                   and 3-engineers.md, plus any extra guide for one kind of reader. A project with guides/ uses
                   the short README and sorts its other files by what they are (both below)
  skills/          optional. Each skill in its own folder, named as the skill is, with a SKILL.md: the Agent Skills layout.
                   Each is listed in the repository's .claude-plugin/marketplace.json, so standard installers find it
  templates/       optional. Files a person copies and fills in
  mcp/             optional. An MCP server, with a README.md
  level-2-files/   the earlier home of skills and templates, with a README.md. Not beside guides/
  level-3-files/   the earlier home of connections for agents, with a README.md. Not beside guides/
  _build/          optional. What the project is built from
  quality-results/ the evidence: README.md says what was checked, by whom, with links to the raw results
  *.html           optional. Generated master pages to open first, at most two, each saying so at the top
Nothing else sits beside them.

The short README, for a project with guides/. It is a product page for people; detail goes in a guide or AGENTS.md.
  A picture of the tool or its result comes before the first heading (icons and buttons do not count).
  At most 450 words above the Questions section, outside the prompt and any folded answers (<details>).
  The prompt under '## Try it now' is repeated word for word in guides/1-quick-start.md.

The earlier layout, still used by drafts/project-method and its scaffold: README.md, AGENTS.md, gates.json,
base/ with a README.md, and level-1/ to level-3/ folders each with a README.md.
Exit code 1 if any rule is broken.
"""
import json, os, re, sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
root = os.path.abspath(sys.argv[1]); problems = []; name = os.path.basename(root)
exists = lambda *p: os.path.exists(os.path.join(root, *p))
text = open(os.path.join(root, "README.md"), encoding="utf-8").read() if exists("README.md") else ""
folders = sorted(int(m.group(1)) for d in os.listdir(root) if (m := re.fullmatch(r"level-(\d+)", d)))
if folders or exists("gates.json"):                                  # the earlier layout
    for need in ("README.md", "AGENTS.md", "gates.json", "base/README.md", "level-1/README.md"):
        if not exists(need): problems.append(f"missing {need}")
    for mark in ("**Think of it as**", "**North Star:**", "## Use it today", "## How it is laid out", "## Status"):
        if mark not in text: problems.append(f"README.md has no '{mark}'")
    if folders != list(range(1, len(folders) + 1)) or len(folders) > 3: problems.append(f"levels must be numbered 1 to 3 in order. Found {folders}")
    for n in folders:
        if not exists(f"level-{n}", "README.md"): problems.append(f"level-{n} has no README.md")
    if exists("gates.json"):
        try:
            for g in json.load(open(os.path.join(root, "gates.json"), encoding="utf-8")):
                if not all(g.get(k) for k in ("name", "proves", "run")): problems.append(f"gate {g.get('name', '?')} needs a name, what it proves and a command")
        except ValueError as e:
            problems.append(f"gates.json does not parse: {e}")
else:                                                                # the showcase layout
    for need in ("README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "base", "quality-results/README.md"):
        if not exists(need): problems.append(f"missing {need}")
    if "## Status" not in text: problems.append("README.md has no '## Status' (who has and has not tried it)")
    if not re.search(r"^## Get started", text, re.M): problems.append("README.md has no section starting '## Get started' (the first run)")
    if exists("base"):
        inside = os.listdir(os.path.join(root, "base"))
        if not inside: problems.append("base/ is empty")
        if len(inside) > 6: problems.append(f"base/ holds {len(inside)} things. Six at most: it is what a beginner opens")
        sub = [d for d in inside if os.path.isdir(os.path.join(root, "base", d)) and d not in ("examples", "template")]
        if sub: problems.append("base/ may hold two folders, template/ and examples/. Found: " + ", ".join(sorted(sub)))
        if exists("base", "examples"):
            ex = os.listdir(os.path.join(root, "base", "examples"))
            if not ex: problems.append("base/examples/ is empty")
    for lv in ("level-2-files", "level-3-files"):
        if exists(lv) and not exists(lv, "README.md"): problems.append(f"{lv}/ has no README.md")
    if exists("level-3-files") and not exists("level-2-files"): problems.append("level-3-files/ without level-2-files/")
    if exists("guides"):                                             # the short README and its guides
        GUIDES = ("1-quick-start.md", "2-business.md", "3-engineers.md")
        found = sorted(os.listdir(os.path.join(root, "guides")))
        if "1-quick-start.md" not in found: problems.append("guides/ has no 1-quick-start.md")
        odd = [f for f in found if not f.endswith(".md") or (re.match(r"\d", f) and f not in GUIDES)]
        if odd: problems.append("guides/ holds Markdown guides, and the numbered ones are " + ", ".join(GUIDES) + ". Found: " + ", ".join(odd))
        for lv in ("level-2-files", "level-3-files"):
            if exists(lv): problems.append(f"{lv}/ sits beside guides/. Sort its files by what they are: skills/, templates/, mcp/")
        top = re.split(r"^## ", text, maxsplit=1, flags=re.M)[0]
        pictures = [m for m in re.findall(r"<img[^>]*?src=\"([^\"]+)\"|!\[[^\]]*\]\(([^)\s]+)", top) if not re.search(r"icon|btn-|avatar", m[0] or m[1])]
        if not pictures: problems.append("README.md shows no picture of the tool or its result before the first heading")
        top = re.split(r"^## Questions\b", text, maxsplit=1, flags=re.M)[0]      # the questions sit late, for search
        seen = re.sub(r"<details>.*?</details>|```.*?```|<!--.*?-->|<[^>]+>|!\[[^\]]*\]\([^)]*\)", " ", top, flags=re.S)
        seen = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", seen)                 # a link reads as its words
        words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’./%$-]*", re.sub(r"https?://\S+|[#*_`>|~-]+", " ", seen)))
        if words > 450: problems.append(f"README.md has {words} words above the Questions section, outside the prompt. 450 at most: move detail to a guide")
        prompt = re.search(r"^## Try it now.*?```[a-z]*\n(.*?)\n```", text, re.M | re.S)
        if not prompt: problems.append("README.md has no prompt in a code block under '## Try it now'")
        elif "1-quick-start.md" in found and prompt.group(1) not in open(os.path.join(root, "guides", "1-quick-start.md"), encoding="utf-8").read():
            problems.append("guides/1-quick-start.md does not repeat the README's try-it prompt word for word")
    if exists("skills"):                                             # the Agent Skills layout: skills/<name>/SKILL.md, name: <name>
        for d in sorted(os.listdir(os.path.join(root, "skills"))):
            if not exists("skills", d, "SKILL.md"): problems.append(f"skills/{d} has no SKILL.md"); continue
            named = re.search(r"^name:\s*(\S+)", open(os.path.join(root, "skills", d, "SKILL.md"), encoding="utf-8").read(), re.M)
            if not named or named.group(1) != d: problems.append(f"skills/{d}/SKILL.md must say 'name: {d}': a skill is named as its folder is")
            # base/SKILL.md is the address prompts in use link to. Where a project keeps it beside the skill folder, the two must not drift.
            if d == name and exists("base", "SKILL.md") and open(os.path.join(root, "base", "SKILL.md"), encoding="utf-8").read() != open(os.path.join(root, "skills", d, "SKILL.md"), encoding="utf-8").read():
                problems.append(f"base/SKILL.md and skills/{d}/SKILL.md differ. They are one skill at two addresses: copy skills/{d}/SKILL.md over base/SKILL.md")
            market = os.path.join(root, "..", "..", ".claude-plugin", "marketplace.json")
            if os.path.exists(market) and f"./projects/{name}/skills/{d}" not in [p.get("source") for p in json.load(open(market, encoding="utf-8")).get("plugins", [])]:
                problems.append(f"skills/{d} is not in .claude-plugin/marketplace.json. Add an entry with source ./projects/{name}/skills/{d}, so installers find it")
    if exists("mcp") and not exists("mcp", "README.md"): problems.append("mcp/ has no README.md")
    allowed = {"README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "base", "guides", "skills", "templates", "mcp", "level-2-files", "level-3-files", "_build", "quality-results"}
    pages = sorted(d for d in os.listdir(root) if d.endswith(".html") and os.path.isfile(os.path.join(root, d)))
    if len(pages) > 2: problems.append(f"{len(pages)} pages at the root. Two at most: the master pages to open first")
    extra = sorted(d for d in os.listdir(root) if d not in allowed and d not in pages and not d.startswith("."))
    if extra: problems.append("found beside base/, and not part of the layout: " + ", ".join(extra))
if problems:
    print(f"{name}: {len(problems)} problem(s)"); [print("  " + p) for p in problems]; sys.exit(1)
print(f"{name}: layout ok")
