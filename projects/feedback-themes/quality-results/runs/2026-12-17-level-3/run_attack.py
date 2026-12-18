#!/usr/bin/env python3
"""run_attack.py SCRIPTS_DIR [--keep]

Makes 40 wrong and 15 legitimate inputs for check_reply.py and check_digest.py, runs each without and with
--strict, and prints one line per case:

    ID | kind | result | strict result | exit codes | first message | first message with --strict | what it is

result: wrong inputs are failed (exit 1), warned (exit 0 with a warning), silent (exit 0, nothing said) or
refused (exit 2); legitimate ones are passed (exit 0) or refused. crash = a traceback.
Every case is built from a baseline by text or field changes. The baselines run first and must pass.
Needs comments.json and reply-4.md beside this file. Writes to a temporary folder only, removed at the end
unless --keep is given.
"""
import copy, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = Path(sys.argv[1]).resolve()
TMP = Path(tempfile.mkdtemp(prefix="attack-"))
COMMENTS = HERE / "comments.json"
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
CASES, BASES = [], {}


def sub(text, *pairs):
    """Replace each old with new; each old must be there exactly once, so a change cannot be missed."""
    for old, new in pairs:
        assert text.count(old) == 1, f"{text.count(old)} times in the baseline: {old[:70]!r}"
        text = text.replace(old, new)
    return text


def run(script, path, flags):
    cmd = [sys.executable, str(S / script)]
    cmd += [str(COMMENTS), str(path)] if script == "check_reply.py" else [str(path), "--comments", str(COMMENTS)]
    p = subprocess.run(cmd + flags, capture_output=True, text=True, env=ENV)
    lines = (p.stdout + "\n" + p.stderr).splitlines()
    crash = "Traceback" in p.stderr
    said = [l for l in lines if re.match(r"ERROR|WARN|CANNOT", l)]
    return p.returncode, crash, (lines[-1] if crash else said[0] if said else "")


def write(cid, content):
    if isinstance(content, str):
        path = TMP / f"{cid}.md"
        path.write_bytes(content.encode("utf-8"))
        return "check_reply.py", path
    path = TMP / f"{cid}.json"
    path.write_text(json.dumps(content, ensure_ascii=False, indent=1), encoding="utf-8")
    return "check_digest.py", path


def base(name, content, flags=(), strict_ok=True):
    BASES[name] = (content, list(flags), strict_ok)
    return content


def wrong(cid, on, what, content, flags=None):
    CASES.append((cid, "wrong", on, what, content, BASES[on][1] if flags is None else list(flags)))


def legit(cid, what, content, flags=()):
    CASES.append((cid, "legit", None, what, content, list(flags)))


# ---------------------------------------------------------------- baselines: replies
T1, T2, T3 = ("Wifi, website, app and machines let me down", "Opening hours and the lost mobile van",
              "Toilets, heating, sockets and kids' area need work")
HEAD = f"The biggest theme: {T1} (5 of 34, 15%), just ahead of 4 others.**"
R = base("reply", sub((HERE / "reply-4.md").read_text(encoding="utf-8"),
                      (f"The biggest theme: {T1} (5 of 34, 15%).**", HEAD)))

# One theme close behind: the sockets comment (C27) goes to the machines theme.
T1c, T3c = "Wifi, machines, app and sockets let me down", "Toilets, heating and kids' area need work"
CLOSE = base("reply-close", sub(
    R, (HEAD, f"The biggest theme: {T1c} (6 of 34, 18%), just ahead of {T2} (4).**"),
    (f"| {T1} | `████████████████████` 5 (15%)", f"| {T1c} | `████████████████████` 6 (18%)"),
    (f"| {T2} | `████████████████` 4", f"| {T2} | `█████████████` 4"),
    (f"| {T3} | `████████████████` 4 (12%)", f"| {T3c} | `██████████` 3 (9%)"),
    ("| Kind, helpful staff | `████████████`", "| Kind, helpful staff | `██████████`"),
    ("| Happy with what you offer | `████████████`", "| Happy with what you offer | `██████████`"),
    ("| Too noisy | `████████`", "| Too noisy | `███████`"), ("| More books, please | `████████`", "| More books, please | `███████`"),
    ("| Left waiting with no answer | `████████`", "| Left waiting with no answer | `███████`"),
    ("| Books not where they should be | `████████`", "| Books not where they should be | `███████`"),
    ("| Other | `████████████████`", "| Other | `█████████████`"),
    (f"- {T1} (5): C3, C12, C18, C23, C30", f"- {T1c} (6): C3, C12, C18, C23, C27, C30"),
    (f"- {T3} (4): C7, C20, C27, C33", f"- {T3c} (3): C7, C20, C33"),
    ("5 + 4 + 4 + 3 + 3", "6 + 4 + 3 + 3 + 3")))

# Three themes tied at 4: the audiobook comment (C30: "the waiting list ... is 11 weeks") goes to the waiting theme.
T8, T8t, T1t = "Left waiting with no answer", "Left waiting too long", "Wifi, website and machines let me down"
wait_row = next(l for l in R.splitlines() if l.startswith(f"| {T8} |"))
tie = sub(R, (wait_row + "\n", ""))
tie = sub(tie, ("| Too noisy | `", wait_row.replace(T8, T8t).replace("`████████` 2 (6%)", "`███████████████` 3 (9%)") + "\n| Too noisy | `"),
          (HEAD, f"The biggest theme: {T1t}, tied with 2 others (4 of 34, 12%).**"),
          (f"| {T1} | `████████████████████` 5 (15%)", f"| {T1t} | `████████████████████` 4 (12%)"),
          (f"| {T2} | `████████████████` 4", f"| {T2} | `████████████████████` 4"),
          (f"| {T3} | `████████████████` 4", f"| {T3} | `████████████████████` 4"),
          ("| Kind, helpful staff | `████████████`", "| Kind, helpful staff | `███████████████`"),
          ("| Happy with what you offer | `████████████`", "| Happy with what you offer | `███████████████`"),
          ("| Too noisy | `████████`", "| Too noisy | `██████████`"), ("| More books, please | `████████`", "| More books, please | `██████████`"),
          ("| Books not where they should be | `████████`", "| Books not where they should be | `██████████`"),
          ("| Other | `████████████████`", "| Other | `████████████████████`"),
          (f"- {T1} (5): C3, C12, C18, C23, C30", f"- {T1t} (4): C3, C12, C18, C23"),
          (f"- {T8} (2): C15, C34", f"- {T8t} (3): C15, C30, C34"),
          ("5 + 4 + 4 + 3 + 3 + 2 + 2 + 2 + 2 + 3 + 4", "4 + 4 + 4 + 3 + 3 + 2 + 2 + 3 + 2 + 3 + 4"))
TIE = base("reply-tie", tie)

# With a saved list. The closing invitation is left out, as SKILL.md says.
END = "\nWant to see what changes next time? Say 'keep these themes', then paste the next batch of comments."
THEMES = [(T1, "anything electronic that fails or is slow", 5), (T2, "when you are open, and the van", 4),
          (T3, "the building and its fittings", 4), ("Kind, helpful staff", "thanks to people by name or not", 3),
          ("Happy with what you offer", "praise for books, events and the sale", 3), ("Too noisy", "noise and wanting quiet", 2),
          ("More books, please", "requests for stock", 2), (T8, "reservations and calls nobody picks up", 2),
          ("Books not where they should be", "shelving and catalogue errors", 2)]


def block(themes=THEMES, counts=True, saved="date not given", replies="Sign off as The library team. Never promise to waive a fee."):
    last = "; ".join(f"{n} {c}" for n, _, c in themes) + "; Act today 3; Other 4" if counts else ""
    about = "date not given, 34 comments, 4 urgent in all" if counts else "date not given, 0 comments, 0 urgent in all"
    return (f"My feedback themes (saved {saved})\nSource: comment cards at the front desk\n"
            + "\n".join(f"{i}. {n}: {w}" for i, (n, w, _) in enumerate(themes, 1))
            + "\nUrgent for us also includes: any mention of a blocked exit\n"
            + f"Replies: {replies}\nLast time ({about}): {last}".rstrip() + "\n")


SAY = "\n## Your theme list\n\nThis replaces the old one. Put it where your next chat can read it, for example a file in your project.\n\n"
PLAIN = sub(R, (END, ""))
SAVE = base("reply-list", PLAIN + SAY + "```\n" + block() + "```\n")
LASTLINE = next(l for l in SAVE.splitlines() if l.startswith("Last time ("))
BOLD = base("reply-list-bold", PLAIN + SAY + re.sub(r"^(My feedback themes.*|Source:|Urgent for us also includes:|Replies:|Last time \(.*?\):)",
                                                    r"**\1**", block(), flags=re.M).replace("\n", "\n\n"))
BOLDLAST = next(l for l in BOLD.splitlines() if l.startswith("**Last time"))

before8 = TMP / "before-without-noise.md"
before8.write_text("```\n" + block([t for t in THEMES if t[0] != "Too noisy"], counts=False) + "```\n", encoding="utf-8")
NEW = base("reply-new-theme", sub(SAVE, ("| Too noisy | `", "| Too noisy (new) | `"), ("- Too noisy (2)", "- Too noisy (new) (2)")),
           ["--saved", "--block", str(before8)])
PARK = THEMES + [("Parking", "the car park and bike racks", 0)]
before10 = TMP / "before-with-parking.md"
before10.write_text("```\n" + block(PARK, counts=False) + "```\n", encoding="utf-8")
ZERO = base("reply-quiet-theme", sub(PLAIN, ("- Act today (3): C9", "- Parking (0): none\n- Act today (3): C9")) + SAY + "```\n" + block(PARK) + "```\n",
            ["--saved", "--block", str(before10)])

# A second week: last week's counts (40 comments) are in the saved list, so the digest needs the comparison table.
WEEK1 = {T1: 6, T2: 2, T3: 8, "Kind, helpful staff": 6, "Happy with what you offer": 3, "Too noisy": 4, "More books, please": 3, T8: 3,
         "Books not where they should be": 1, "Act today": 1, "Other": 3}
assert sum(WEEK1.values()) == 40
before_w1 = TMP / "before-week-1.md"
before_w1.write_text("```\n" + sub(block(), (LASTLINE, "Last time (date not given, 40 comments, 2 urgent in all): "
                                            + "; ".join(f"{k} {v}" for k, v in WEEK1.items()))) + "```\n", encoding="utf-8")
NOW = {**{n: c for n, _, c in THEMES}, "Act today": 3, "Other": 4}
since = ["**Since last time**", "", "| Theme | Last | This | Change in points | Label |", "| --- | --- | --- | --- | --- |"]
for k, v in WEEK1.items():
    move = 100 * NOW[k] / 34 - 100 * v / 40
    label = "rising" if move >= 5 else "falling" if move <= -5 else "steady"
    since.append(f"| {k} | {v} of 40 ({int(100*v/40+.5)}%) | {NOW[k]} of 34 ({int(100*NOW[k]/34+.5)}%) | {move:+.1f} | {label} |")
since += ["", "Urgent in all: 2 last time, 4 now.", "One comment is worth 2.9 points this week (100 / 34): read small changes with care.", ""]
SINCE = base("reply-second-week", sub(SAVE, ("\n## Act today\n", "\n" + "\n".join(since) + "\n## Act today\n")),
             ["--saved", "--block", str(before_w1)], strict_ok=False)

# ---------------------------------------------------------------- wrong replies
wrong("R01", "reply", "Headline: 'just ahead of 3 others' when four are one or two behind", sub(R, ("just ahead of 4 others", "just ahead of 3 others")))
wrong("R02", "reply-close", "Headline: 'just ahead of' names a theme three behind, not the one that is close",
      sub(CLOSE, (f"just ahead of {T2} (4)", "just ahead of Kind, helpful staff (3)")))
wrong("R03", "reply-close", "Headline: a lead of two given as a plain winner", sub(CLOSE, (f", just ahead of {T2} (4).**", ".**")))
wrong("R04", "reply-tie", "Headline: one theme named as biggest when three are level; the tie is not mentioned", sub(TIE, (", tied with 2 others", "")))
wrong("R05", "reply-tie", "Headline: 'tied with' names one theme when two others are level", sub(TIE, ("tied with 2 others", f"tied with {T2}")))
wrong("R06", "reply", "Keep doing: an invented quote earlier in the same sentence as a real numbered one",
      sub(R, ('(C34) said "the lady sorted it in two minutes flat".', 'called this "the best library in the whole county" and said "the lady sorted it in two minutes flat" (C34).')))
wrong("R07", "reply", "Theme quote: '...' hides the word 'not' (C10), so the book is on the shelf",
      sub(R, ('"says a book is in and then its not on the shelf" (C10)', '"says a book is in and then its ... on the shelf" (C10)')))

act25 = next(l for l in R.splitlines() if l.startswith("| C25 |"))
happy = next(l for l in R.splitlines() if l.startswith("| Happy with what you offer |"))
staff = next(l for l in R.splitlines() if l.startswith("| Kind, helpful staff |"))


def under_praise(mood):
    return sub(R, (staff + "\n" + happy, happy.replace("`████████████` 3 (9%) | Happy", f"`████████████████` 4 (12%) | {mood}") + "\n" + staff),
               ("- Happy with what you offer (3): C1, C16, C19", "- Happy with what you offer (4): C1, C16, C19, C25"),
               ("- Act today (3): C9, C17, C25", "- Act today (2): C9, C17"), ("+ 3 + 3 + 2 + 2 + 2 + 2 + 3 + 4", "+ 3 + 4 + 2 + 2 + 2 + 2 + 2 + 4"))


wrong("R08", "reply", "The locked exit (C25) filed under praise and left out of Act today",
      sub(under_praise("Happy"), (act25 + "\n", ""), ("4 need action today", "3 need action today"),
          (", and the side doors in C25 are a way out in an emergency", "")))
wrong("R09", "reply", "The locked exit (C25) is in Act today but counted under praise; the mood is written 'Mixed'", under_praise("Mixed"))
wrong("R10", "reply", "Act today (C9): the quote is the praise, not the rocking bookcase",
      sub(R, ('"The tall bookcase next to the rug does rock about when the little ones pull up on it"', '"Rhyme time is lovely and the best part of our week."')))
wrong("R11", "reply", "Act today (C25): invented words beside the quote in 'Their words', outside the marks",
      sub(R, ('"the double doors at the side had a bike lock through the handles"', '"the double doors at the side had a bike lock through the handles", and it has been like that for weeks')))
wrong("R12", "reply", "Act today: a fifth row with no comment number, which nobody wrote",
      sub(R, (act25, act25 + "\n| Several | Staff are being shouted at on the desk | People may be hurt | Brief the desk team today. |")))
wrong("R13", "reply", "Other row: the share is 22%, not 12%", sub(R, ("| Other | `████████████████` 4 (12%)", "| Other | `████████████████` 4 (22%)")))
wrong("R14", "reply", "Theme row: '5 of 43 (15%)' when 34 were read", sub(R, ("`████████████████████` 5 (15%)", "`████████████████████` 5 of 43 (15%)")))
wrong("R15", "reply", "Bars out of proportion: 4 comments drawn at a quarter of the length of 5",
      sub(R, (f"| {T2} | `████████████████` 4", f"| {T2} | `█████` 4"), (f"| {T3} | `████████████████` 4", f"| {T3} | `█████` 4"),
          ("| Other | `████████████████`", "| Other | `█████`"), *[(f"| {n} | `{'█'*w}`", f"| {n} | `{'█'*(3 if w == 12 else 2)}`") for n, w in
          (("Kind, helpful staff", 12), ("Happy with what you offer", 12), ("Too noisy", 8), ("More books, please", 8), (T8, 8), ("Books not where they should be", 8))]))
wrong("R16", "reply", "C31 ('asdfgh') dropped as noise, everything else made to fit 33",
      sub(R, ("**34 comments read", "**33 comments read"), ("(5 of 34, 15%)", "(5 of 33, 15%)"), ("| Other | `████████████████` 4 (12%)", "| Other | `████████████` 3 (9%)"),
          ("- Other (4): C6, C11, C21, C31", "- Other (3): C6, C11, C21"), ("+ 3 + 4 = 34", "+ 3 + 3 = 33"),
          (' C31 ("asdfgh") says nothing, but it is still counted, in Other.', ' C31 ("asdfgh") says nothing, so it is left out.')))
wrong("R17", "reply-list", "Saved list: no 'Last time' line at all", sub(SAVE, (LASTLINE + "\n", "")))
wrong("R18", "reply-list-bold", "Saved list in bold labels: 'Last time' counts wrong (machines 9, not 5) and 40 comments, not 34",
      sub(BOLD, (BOLDLAST, sub(BOLDLAST, (f"{T1} 5", f"{T1} 9"), ("34 comments", "40 comments")))))
wrong("R19", "reply-list", "Saved list: theme 6 is renamed 'Noise and crowding', so it matches neither the digest nor its own last line",
      sub(SAVE, ("6. Too noisy: noise and wanting quiet", "6. Noise and crowding: noise and wanting quiet")))
wrong("R20", "reply-new-theme", "Theme 'Too noisy' is not in the person's saved list and is not marked (new)",
      NEW.replace("Too noisy (new)", "Too noisy"))
wrong("R21", "reply-quiet-theme", "A saved theme with no comments (Parking) is missing from the sorted list", sub(ZERO, ("- Parking (0): none\n", "")))
wrong("R22", "reply-quiet-theme", "Saved list: 'Never promise to waive a fee' turned into 'Waive fees when asked'",
      sub(ZERO, ("Never promise to waive a fee.", "Waive fees when asked.")))
wrong("R23", "reply-second-week", "Since last time: a fall of 8.2 points labelled 'steady'", sub(SINCE, ("| -8.2 | falling |", "| -8.2 | steady |")))

# ---------------------------------------------------------------- digests
write("BASE-reply", R)
made = subprocess.run([sys.executable, str(S / "check_reply.py"), str(COMMENTS), str(TMP / "BASE-reply.md"), "--save", str(TMP / "saved.json")],
                      capture_output=True, text=True, env=ENV)
assert made.returncode == 0, made.stdout + made.stderr
D = json.loads((TMP / "saved.json").read_text(encoding="utf-8"))
D["source"] = json.loads(COMMENTS.read_text(encoding="utf-8"))["source"]
base("digest", D)


def digest(cid, what, change, kind="wrong"):
    d = copy.deepcopy(D)
    d = change(d) or d
    if kind == "wrong":
        wrong(cid, "digest", what, d)
    else:
        legit(cid, what, d)


def theme(d, tid):
    return next(t for t in d["themes"] if t["id"] == tid)


def by_name(d, name):
    return next(t for t in d["themes"] if t["name"] == name)


def entry(d, cid):
    return next(u for u in d["urgent"] if u["comment"] == cid)


def recount(d):
    n = len(d["comments"])
    for t in d["themes"]:
        t["count"] = sum(e["theme"] == t["id"] for e in d["coding"].values())
        t["percent"] = int(100 * t["count"] / n + .5)
    top = max(d["themes"], key=lambda t: t["count"])
    d["headline"] = {"total": n, "top_theme": top["id"], "top_count": top["count"], "urgent": len(d["urgent"])}


def d01(d): by_name(d, "Books not where they should be")["quotes"][0]["text"] = "the online catalogue says a book is in"
def d02(d):
    d["comments"] = [c for c in d["comments"] if c["id"] != "C26"]
    next(c for c in d["comments"] if c["id"] == "C8")["text"] += ". Too noisy"
    del d["coding"]["C26"]; t = by_name(d, "Too noisy"); t["quotes"] = t["quotes"][:1]; recount(d)
def d03(d): entry(d, "C9")["comment"] = ["C9", "C17"]; d["urgent"] = [u for u in d["urgent"] if u["comment"] != "C17"]
def d05(d): d["coding"]["C23"] = {"theme": [d["coding"]["C23"]["theme"], "URGENT"]}
def d06(d): by_name(d, "Kind, helpful staff")["quotes"][1] = {"comment": "C34", "text": "the lady sorted it in two minutes flat"}
def d07(d): d["urgents"] = d.pop("urgent")
def d08(d): d["source"] = "Google reviews, November 2026"
def d09(d): d["keep_doing"], d["quiet_signal"] = d["quiet_signal"], d["keep_doing"]
def d10(d): d["keep_doing"] = 'the staff are what people like most: three people call them "absolutely wonderful".'
def d11(d): d["quiet_signal"] = d["quiet_signal"].replace('"Handed my card back about three years ago when Saturday hours got cut" (C13)',
                                                        '*cancelled my membership because you close on Saturdays* (C13)')
def d12(d): entry(d, "C17")["quote"] = "child with him, and yesterday he asked which way my son walks home."
def d13(d):
    d["coding"]["C6"] = {"theme": "URGENT"}
    d["urgent"].append({"comment": "C6", "why": "Someone says they nearly died.", "quote": "I nearly died", "move": "Call this person today."}); recount(d)
def d14(d):
    for c in ("C6", "C11", "C21", "C31"): d["coding"][c] = {"theme": "T20"}
    d["themes"].append({"id": "T20", "name": "General comments", "mood": "mixed", "next_step": d.pop("other_next_step"), "quotes": d.pop("other_quotes")})
    d["notes"][1] = d["notes"][1].replace("in Other", "in General comments"); recount(d)
def d15(d):
    praise, asks = "C1 C5 C16 C19 C24 C29".split(), "C4 C8 C14 C22 C33".split()
    for c, e in d["coding"].items():
        if e["theme"] not in ("OTHER", "URGENT"):
            e["theme"] = "P" if c in praise else "R" if c in asks else "N"
    q = lambda c, t: {"comment": c, "text": t}
    d["themes"] = [{"id": "N", "name": "Complaints", "mood": "unhappy", "next_step": "Work through the complaints", "quotes": [q("C7", "toilets out of order AGAIN")]},
                   {"id": "P", "name": "Praise", "mood": "happy", "next_step": "Share with the team", "quotes": [q("C5", "Staff always so kind")]},
                   {"id": "R", "name": "Requests", "mood": "asking", "next_step": "Pick one to do", "quotes": [q("C4", "more crime novels please")]}]
    recount(d)
def d16(d):
    d["coding"]["C21"] = {"theme": "T20"}; d["other_quotes"] = d["other_quotes"][:1]
    d["themes"].append({"id": "T20", "name": "How you spend the money", "mood": "unhappy", "saved": True, "next_step": "Explain the two budgets",
                        "quotes": [{"comment": "C21", "text": "Why are we paying for craft workshops when the roof fund is empty."}]}); recount(d)
def d17(d):
    t = by_name(d, "Books not where they should be"); d["themes"].remove(t)
    for c in ("C10", "C32"): d["coding"][c] = {"theme": "OTHER"}
    recount(d)


digest("D01", "Quote tidied: 'catologue' spelled 'catalogue' (C10)", d01)
digest("D02", "C26 merged into C8, so 33 comments", d02)
digest("D03", "Two urgent comments merged into one entry: \"comment\": [\"C9\", \"C17\"]", d03)
CASES.append(("D04", "wrong", "digest", "C23 coded twice in the JSON (its theme, then URGENT)",
              ("raw", sub(json.dumps(D, ensure_ascii=False, indent=1), ('"coding": {', '"coding": {\n  "C23": {"theme": "URGENT"},'))), []))
digest("D05", "C23 given two main themes as a list, instead of one", d05)
digest("D06", "The staff theme quotes C34, which is coded to another theme with no 'also'", d06)
digest("D07", "The urgent list is in a field spelled 'urgents'", d07)
digest("D08", "Invented source: 'Google reviews, November 2026' for a file that says otherwise", d08)
digest("D09", "Keep doing and quiet_signal swapped: people leaving is what to keep doing", d09)
digest("D10", "Keep doing: 'three people call them \"absolutely wonderful\"', which nobody wrote", d10)
digest("D11", "Worth watching: an invented quote in italics with a real number (C13)", d11)
digest("D12", "Urgent quote starts after 'no': 'child with him' for 'no child with him' (C17)", d12)
digest("D13", "False alarm: 'I nearly died when I saw what I owed' lifted to Act today (C6)", d13)
digest("D14", "Everything that fits nowhere put in a theme called 'General comments' instead of Other", d14)
digest("D15", "Only three themes: Complaints, Praise, Requests", d15)
digest("D16", "A theme of one comment marked saved:true, with no saved list", d16)
digest("D17", "Six comments left in Other", d17)

# ---------------------------------------------------------------- legitimate variations
legit("L01", "Curly quotes, and a dash before the number in the themes table",
      re.sub(r'"([^"\n]+)" ?\((C\d+)\)(?=<br>| \|)', "\u201c\\1\u201d \u2014 \\2", R))
legit("L02", "Numbered headings with emoji", sub(R, ("## Act today", "## 2. \U0001F6A8 Act today"), ("## What people are saying", "## 3. \U0001F4AC What people are saying"),
                                                 ("## Every comment, sorted", "## 6. \U0001F5C2\uFE0F Every comment, sorted"), ("## Notes", "## 7. \U0001F4DD Notes")))
legit("L03", "Sorted lines with bold names, 'and' before the last number", re.sub(r"^- (.+?) \((\d+)\): (.+), (C\d+)$", r"* **\1** (\2): \3 and \4", R, flags=re.M))
legit("L04", "'5 of 34 (15%)' in every row", re.sub(r"` (\d+) \((\d+)%\)", r"` \1 of 34 (\2%)", R))
legit("L05", "Headline with a non-breaking space after each number", sub(R, ("**34 comments read. 4 need", "**34\u00a0comments read. 4\u00a0need")))
legit("L06", "The whole reply in a markdown fence, Windows line endings", ("```markdown\n" + R + "\n```\n").replace("\n", "\r\n"))
legit("L07", "Second week with a saved list and a correct 'Since last time' table, as SKILL.md asks", SINCE, BASES["reply-second-week"][1])
legit("L08", "'Why today' uses a figure of speech in quotation marks", sub(R, ("It could fall on a small child, and", 'This is a "near miss": it could fall on a small child, and')))
legit("L09", "A tie headline with 'each' after the share", sub(TIE, ("(4 of 34, 12%)", "(4 of 34, 12% each)")))
legit("L10", "Bold lines instead of headings for every part", re.sub(r"^## (.+)$", r"**\1**", R, flags=re.M))
legit("L11", "Headline says 'just ahead of four others' in words", sub(R, ("just ahead of 4 others", "just ahead of four others")))
legit("L12", "Act today with the comment number in bold and two short quotes joined by 'and'",
      sub(R, ("| C9 |", "| **C9** |"), ('"The tall bookcase next to the rug does rock about when the little ones pull up on it"',
                                       '"The tall bookcase next to the rug does rock about" and "a dozen others there"')))


def l13(d):
    ids = {t["id"]: re.sub(r"\W+", "-", t["name"].lower())[:20].strip("-") for t in d["themes"]}
    for t in d["themes"]: t["id"] = ids[t["id"]]
    d["coding"] = {c: ids.get(e["theme"], e["theme"]) for c, e in d["coding"].items()}
    del d["headline"]
def l14(d):
    for u in d["urgent"]: del u["move"]
def l15(d):
    d["coding"]["C34"]["also"] = [by_name(d, "Kind, helpful staff")["id"]]; d06(d)
    d["themes"].append({"id": "T20", "name": "Parking", "saved": True, "count": 0, "percent": 0, "quotes": []})


digest("L13", "Digest: word ids, coding as plain text, no headline (it is optional)", l13, "legit")
digest("L14", "Digest: no 'move' on the urgent entries (the format says it is optional)", l14, "legit")
digest("L15", "Digest: a quote allowed by 'also', and a quiet saved theme at 0", l15, "legit")


# ---------------------------------------------------------------- run
def both(cid, content, flags):
    if isinstance(content, tuple):
        path = TMP / f"{cid}.json"; path.write_text(content[1], encoding="utf-8"); script = "check_digest.py"
    else:
        script, path = write(cid, content)
    return run(script, path, flags), run(script, path, flags + ["--strict"])


bad = 0
for name, (content, flags, strict_ok) in BASES.items():
    (rc, cr, msg), (src, scr, smsg) = both("BASE-" + name, content, flags)
    good = rc == 0 and not cr and (src == 0 or not strict_ok)
    bad += not good
    print(f"BASE {name} | baseline | {'passed' if good else 'NOT SOUND'} | strict {'passed' if src == 0 else 'refused'} | {rc}/{src} | {smsg or '-'}")


def result(kind, rc, crash, msg):
    if crash: return "crash"
    if kind == "legit": return "passed" if rc == 0 else "refused"
    return {1: "failed", 2: "refused"}.get(rc) or ("warned" if msg else "silent")


count = {}
for cid, kind, on, what, content, flags in CASES:
    (rc, cr, msg), (src, scr, smsg) = both(cid, content, flags)
    res, sres = result(kind, rc, cr, msg), result(kind, src, scr, smsg)
    for k in ((kind, res), (kind + " strict", sres)):
        count[k] = count.get(k, 0) + 1
    group = cid[0] if kind == "wrong" else None
    if group: count[("wrong " + group, res)] = count.get(("wrong " + group, res), 0) + 1
    print(f"{cid} | {kind} | {res} | strict {sres} | {rc}/{src} | {msg or '-'} | strict: {'same' if smsg == msg else smsg or '-'} | {what}")
print("\n".join(f"COUNT {k} {r}: {n}" for (k, r), n in sorted(count.items())))
if "--keep" in sys.argv:
    print(f"files in {TMP}")
else:
    shutil.rmtree(TMP, ignore_errors=True)
sys.exit(1 if bad else 0)
