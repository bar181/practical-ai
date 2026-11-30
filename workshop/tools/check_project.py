"""check_project.py PROJECT_FOLDER: does this folder follow the repository's layout?

The showcase layout, used by everything in projects/. base/ is enough to try the tool.
  README.md        a landing page: the value, examples, a "Get started" section and a Status section
  AGENTS.md        instructions for AI agents
  CLAUDE.md        points Claude Code at AGENTS.md
  LICENSE
  base/            the few files a beginner needs: six things at most, counting an optional template/ folder to copy and an optional examples/ folder of worked examples (a file, or a folder for a complete tool).
                   A project whose product is a public gist may have no base/: its gist, in level-2-files/gist/, is what a beginner opens
  guides/          optional. One guide per level of use (projects/agentic-process/base/LEVELS.md): 1-instant.md,
                   2-business.md and 3-engineers.md, each only where its level applies, plus any extra guide for
                   one kind of reader. A project with guides/ uses the short README, sorts its other files by what
                   they are, and carries _build/site.json (all below)
  skills/          optional. Each skill in its own folder, named as the skill is, with a SKILL.md: the Agent Skills layout.
                   Each is listed in the repository's .claude-plugin/marketplace.json, so standard installers find it
  templates/       optional. Files a person copies and fills in
  mcp/             optional. An MCP server, with a README.md
  level-2-files/   the earlier home of skills and templates, with a README.md. Beside guides/ it may keep only a
                   README.md, exact copies of skills/<name>/SKILL.md, because prompts in use link there, and
                   gist/<name>.md idea files, the one place .github/workflows/publish-gists.yml publishes them from
  level-3-files/   the earlier home of connections for agents, with a README.md. Not beside guides/
  _build/          optional. What the project is built from
  quality-results/ the evidence: README.md says what was checked, by whom, with links to the raw results
  *.html           optional. Generated master pages to open first, at most two, each saying so at the top
Nothing else sits beside them.

The short README, for a project with guides/. It is a product page for people; detail goes in a guide or AGENTS.md.
  A picture of the tool or its result comes before the first heading (icons and buttons do not count).
  At most 450 words above the Questions section, outside the prompt and any folded answers (<details>).
  The prompt under '## Try it now' is repeated word for word in guides/1-instant.md.
  A '## Three ways to use <Tool>' section carries each level's headline and links to its guide.

The levels, for a project with guides/: _build/site.json holds "name" and "levels" "1" to "3". A level that
applies has a title, headline, line, audience, use_case, interface, configuration, cta, guide, three to six
acceptance lines and evidence (status: tested, partly tested or not yet tested; text; runs that exist).
Each level that applies names its starting file in "link". Level 1 has configuration "none", prompt "## Try it now",
and a prompt that links to its file as a raw GitHub address; its demos' pictures exist. Level 2 lists its plain-language
commands and its platforms, each tested, simulated or not tested. Level 3 lists capabilities whose paths exist. Once a
level has run, its evidence says what was checked for function and for quality. The three ways section is the README's
first section.
A level that adds nothing has "applies": false and a reason. Each guide is titled '<Tool>: <its level's title>'.
The levels' titles, headlines and use cases differ from each other.

The earlier layout, still used by drafts/project-method and its scaffold: README.md, AGENTS.md, gates.json,
base/ with a README.md, and level-1/ to level-3/ folders each with a README.md.
Exit code 1 if any rule is broken.
"""
import json, os, re, sys

LEVEL_NAMES = {"1": "instant", "2": "business", "3": "engineers"}
LEVEL_FIELDS = ("title", "headline", "line", "audience", "use_case", "interface", "configuration", "cta", "link", "guide", "acceptance", "evidence")
PLATFORM_TESTED = ("tested", "simulated", "not tested")
RAW = "https://raw.githubusercontent.com/bar181/practical-ai/main/projects/"
EVIDENCE = ("tested", "partly tested", "not yet tested")


def check_levels(root, readme, guides):
    """The three levels of use in _build/site.json, against the README, the guides and the folder."""
    out = []
    at = lambda *p: os.path.join(root, *p)
    if not os.path.exists(at("_build", "site.json")):
        return ["a project with guides/ has no _build/site.json: the levels of use, which the README, the guides and the website follow (projects/agentic-process/base/LEVELS.md)"]
    try:
        card = json.load(open(at("_build", "site.json"), encoding="utf-8"))
    except ValueError as e:
        return [f"_build/site.json does not parse: {e}"]
    name, levels = card.get("name", ""), card.get("levels") or {}
    title = re.search(r"^<h1[^>]*>([^<]+)</h1>|^# (.+)$", readme, re.M)
    if not name or not title or name != (title.group(1) or title.group(2)).strip():
        out.append(f"_build/site.json's name '{name}' is not the README's title")
    if sorted(levels) != ["1", "2", "3"]:
        return out + [f"_build/site.json needs levels 1, 2 and 3 (a level that adds nothing says \"applies\": false and why). Found: {sorted(levels)}"]
    ways = re.search(r"^## Three ways to use " + re.escape(name) + r"\s*$(.*?)(?=^## )", readme, re.M | re.S)
    if not ways:
        out.append(f"README.md has no '## Three ways to use {name}' section")
    elif not re.match(r"## Three ways to use", (re.search(r"^## .*$", readme, re.M) or [""])[0]):
        out.append("README.md's first section is not '## Three ways to use ...': how to run each level goes at the top")
    seen = {"title": {}, "headline": {}, "use_case": {}}
    for n in ("1", "2", "3"):
        lv, tag = levels[n], f"level {n}"
        if lv.get("applies") is False:
            if not lv.get("reason"): out.append(f"{tag} does not apply, and says no reason")
            elif ways and lv["reason"] not in ways.group(1): out.append(f"README.md's three ways section does not give {tag}'s reason for leaving it out")
            continue
        missing = [f for f in LEVEL_FIELDS if not lv.get(f)]
        if missing: out.append(f"{tag} in _build/site.json lacks: " + ", ".join(missing)); continue
        for k in seen:
            if lv[k] in seen[k].values(): out.append(f"{tag}'s {k} repeats another level's: each level does something different")
            seen[k][n] = lv[k]
        acc = lv["acceptance"]
        if not isinstance(acc, list) or not 3 <= len(acc) <= 6: out.append(f"{tag} needs three to six acceptance lines")
        ev = lv["evidence"]
        if ev.get("status") not in EVIDENCE: out.append(f"{tag}'s evidence status is '{ev.get('status')}'. Use one of: " + ", ".join(EVIDENCE))
        if not ev.get("text"): out.append(f"{tag}'s evidence says nothing about who has and has not tried it")
        for r in ev.get("runs", []):
            if not os.path.exists(at(r)): out.append(f"{tag}'s evidence links {r}, which does not exist")
        if ev.get("status") == "tested" and not ev.get("runs"): out.append(f"{tag} is marked tested with no run linked")
        if ev.get("status") in ("tested", "partly tested") and not (ev.get("function") and ev.get("quality")):
            out.append(f"{tag}'s evidence needs 'function' and 'quality': what was checked in each layer, kept apart")
        if not os.path.exists(at(lv["link"])): out.append(f"{tag}'s link {lv['link']} does not exist")
        guide = lv["guide"]
        if guide != f"guides/{n}-{LEVEL_NAMES[n]}.md": out.append(f"{tag}'s guide is guides/{n}-{LEVEL_NAMES[n]}.md, not {guide}")
        elif os.path.basename(guide) not in guides: out.append(f"{tag}'s guide {guide} is missing")
        else:
            first = open(at(guide), encoding="utf-8").readline().strip()
            if first.lower() != f"# {name}: {lv['title']}".lower(): out.append(f"{guide} starts '{first}'; its title is '# {name}: {lv['title']}'")
        if ways and lv["headline"] not in ways.group(1): out.append(f"README.md's three ways section lacks {tag}'s headline, word for word: {lv['headline']}")
        if ways and n != "1" and guide not in ways.group(1): out.append(f"README.md's three ways section does not link {guide}")
        if n == "1":
            if lv["configuration"] != "none": out.append("level 1 needs no set-up: its configuration is \"none\"")
            if lv.get("prompt") != "## Try it now": out.append("level 1's prompt is the README's '## Try it now'")
            block = re.search(r"^## Try it now.*?```[a-z]*\n(.*?)\n```", readme, re.M | re.S)
            raw = RAW + os.path.basename(root) + "/" + lv["link"]
            if block and raw not in block.group(1): out.append(f"level 1's prompt does not link to its file: {raw}")
            for d in lv.get("demos") or []:
                for side in ("before", "after"):
                    pic = d.get(side) or {}
                    if not (pic.get("src") and pic.get("alt")): out.append(f"level 1's demo '{d.get('name')}' {side} needs a src and an alt")
                    elif not os.path.exists(at(pic["src"])): out.append(f"level 1's demo picture {pic['src']} does not exist")
        if n == "2":
            if not lv.get("commands"): out.append("level 2 lists no commands: what a person says in plain words, and what the assistant does")
            plats = lv.get("platforms") or []
            if not plats: out.append("level 2 lists no platforms: each one it is written for, and whether it was tested")
            for pl in plats:
                if pl.get("tested") not in PLATFORM_TESTED: out.append(f"level 2's platform {pl.get('name')} says tested '{pl.get('tested')}'. Use one of: " + ", ".join(PLATFORM_TESTED))
        if n == "3":
            caps = lv.get("capabilities") or []
            if not caps: out.append("level 3 lists no capabilities: what an engineer gets beyond the Level 2 instructions")
            for c in caps:
                if not os.path.exists(at(c.get("path", ""))): out.append(f"level 3's capability {c.get('name')} points at {c.get('path')}, which does not exist")
    return out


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
    gist_dir = os.path.join(root, "level-2-files", "gist")
    gist_only = not exists("base") and os.path.isdir(gist_dir) and any(f.endswith(".md") for f in os.listdir(gist_dir))
    for need in ("README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "quality-results/README.md") + (() if gist_only else ("base",)):
        if not exists(need): problems.append(f"missing {need}")
    if "## Status" not in text: problems.append("README.md has no '## Status' (who has and has not tried it)")
    if not re.search(r"^## (Get started|Three ways to use)", text, re.M): problems.append("README.md has no section starting '## Get started' or '## Three ways to use' (the first run)")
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
        GUIDES = ("1-instant.md", "2-business.md", "3-engineers.md")
        found = sorted(os.listdir(os.path.join(root, "guides")))
        odd = [f for f in found if not f.endswith(".md") or (re.match(r"\d", f) and f not in GUIDES)]
        if odd: problems.append("guides/ holds Markdown guides, and the numbered ones are " + ", ".join(GUIDES) + ". Found: " + ", ".join(odd))
        for lv in ("level-2-files", "level-3-files"):
            if not exists(lv):
                continue
            # A project moved to the final layout may keep an earlier folder only as public addresses: a
            # README.md, exact copies of skills that now live in skills/ (prompts in use link there), and
            # level-2-files/gist/<name>.md idea files, which the publish workflow reads from that path only.
            kept = [os.path.relpath(os.path.join(d, f), os.path.join(root, lv)) for d, _, fs in os.walk(os.path.join(root, lv)) for f in fs]
            odd = [k for k in kept if k != "README.md" and not (lv == "level-2-files" and re.fullmatch(r"gist/[a-z0-9-]+\.md", k)) and not (k.endswith("/SKILL.md") and exists("skills", k) and open(os.path.join(root, lv, k), encoding="utf-8").read() == open(os.path.join(root, "skills", k), encoding="utf-8").read())]
            if odd: problems.append(f"{lv}/ sits beside guides/. It may keep only a README.md, exact copies of skills/<name>/SKILL.md, for addresses in use, and gist/<name>.md idea files. Sort the rest by what they are: skills/, templates/, mcp/. Found: " + ", ".join(odd))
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
        elif "1-instant.md" in found and prompt.group(1) not in open(os.path.join(root, "guides", "1-instant.md"), encoding="utf-8").read():
            problems.append("guides/1-instant.md does not repeat the README's try-it prompt word for word")
        problems.extend(check_levels(root, text, found))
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
