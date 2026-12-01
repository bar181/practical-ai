"""check_film.py FILM.html [--strict] [--json]: does this film page meet the AI Films contract?

A film is one HTML page that plays like a film. This reads the page as text (it runs nothing) and
checks the contract in SKILL.md, one line each:

  C1  one-file     plays offline: no script, stylesheet, font or picture loaded from another site
  C2  page         a <title>, and a viewport meta tag so it fits a phone
  C3  script       the film script: <script type="application/json" id="film-script"> parses, has a
                   title, a kind (explainer or story) and three or more scenes, each with a unique id
                   (lowercase letters, digits, hyphens), a title, a caption, narration and seconds
  C4  facts        an explainer's film script lists facts, each with a claim and a source ("check" is
                   allowed as the source)
  C5  captions     a region with aria-live, so captions reach screen readers
  C6  narration    if the page speaks (speechSynthesis), a control that names the narration or voice
  C7  sound-waits  no autoplay attribute, and if the page makes music (AudioContext), a control that
                   names the music or sound
  C8  controls     buttons for previous, play or pause, and next (by their words or aria-label)
  C9  keys         a keyboard listener (keydown or keyup)
  C10 less-motion  honours prefers-reduced-motion
  C11 scene-links  each scene has an address: the page reads or writes location.hash
  C12 size         under 2 MB (a warning above)

Without --strict a page with no film script gets a warning for C3 and C4, so older films can still be
checked; with --strict that is a failure. --json prints the result for a program:
  {"file": ..., "pass": true|false, "checks": [{"id", "name", "result": "pass|fail|warn", "detail"}]}
Exit code 0 when nothing fails, 1 when something fails, 2 for a usage error. Standard library only.
"""
import json, os, re, sys
from html.parser import HTMLParser

MAX_BYTES = 2 * 1024 * 1024
SCENE_FIELDS = ("id", "title", "caption", "narration")


class Page(HTMLParser):
    """Collects what the checks need: tags with outside addresses, buttons and their words, the film script."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.in_title, self.viewport = "", False, False
        self.outside, self.autoplay, self.live = [], False, False
        self.buttons, self.button = [], None          # each button: its aria-label, title and words
        self.film, self.in_film = None, False
        self.scripts, self.in_script = [], False

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "title": self.in_title = True
        if tag == "meta" and a.get("name", "").lower() == "viewport": self.viewport = True
        if "autoplay" in a: self.autoplay = True
        if "aria-live" in a: self.live = True
        if tag == "link":                              # a link that loads something; preconnect loads nothing
            rel = a.get("rel", "").lower()
            src = a.get("href", "") if any(r in rel for r in ("stylesheet", "preload", "modulepreload", "icon")) else ""
        else:
            src = a.get("src", "")
        if tag in ("script", "img", "link", "audio", "video", "source", "iframe") and re.match(r"(https?:)?//", src or ""):
            self.outside.append(f"<{tag}> {src}")
        if tag == "button" or a.get("role") == "button":
            self.button = [a.get("aria-label", ""), a.get("title", ""), ""]
            self.buttons.append(self.button)
        if tag == "script":
            if a.get("type") == "application/json" and a.get("id") == "film-script": self.in_film, self.film = True, ""
            else: self.in_script = True; self.scripts.append("")

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "button": self.button = None
        if tag == "script": self.in_film = self.in_script = False

    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.button is not None: self.button[2] += data
        if self.in_film: self.film += data
        elif self.in_script: self.scripts[-1] += data


def check(path, strict=False):
    raw = open(path, "rb").read()
    text = raw.decode("utf-8", errors="replace")
    page = Page(); page.feed(text)
    code = "\n".join(page.scripts)
    words = [" ".join(b).lower() for b in page.buttons]
    out = []
    add = lambda cid, name, ok, detail="", warn=False: out.append({"id": cid, "name": name, "result": "pass" if ok else ("warn" if warn else "fail"), "detail": detail})
    has_button = lambda pattern: any(re.search(pattern, w) for w in words)

    # C1: nothing from another site, in tags or in CSS
    css_outside = re.findall(r"@import\s+(?:url\()?['\"]?((?:https?:)?//[^'\")\s]+)|url\(['\"]?((?:https?:)?//[^'\")\s]+)", text)
    outside = page.outside + [f"CSS {a or b}" for a, b in css_outside]
    add("C1", "one-file", not outside, "; ".join(outside[:5]) + (f" and {len(outside) - 5} more" if len(outside) > 5 else ""))

    # C2: a title and a viewport
    missing = [n for n, ok in (("<title>", page.title.strip()), ("viewport meta", page.viewport)) if not ok]
    add("C2", "page", not missing, "missing " + ", ".join(missing) if missing else page.title.strip()[:80])

    # C3 and C4: the film script
    film, problems = None, []
    if page.film is None:
        add("C3", "script", False, 'no <script type="application/json" id="film-script">', warn=not strict)
        add("C4", "facts", False, "no film script to read the facts from", warn=not strict)
    else:
        try:
            film = json.loads(page.film)
        except ValueError as e:
            problems.append(f"does not parse: {e}")
        if isinstance(film, dict):
            if not str(film.get("title", "")).strip(): problems.append("no title")
            if film.get("kind") not in ("explainer", "story"): problems.append(f"kind is {film.get('kind')!r}, not 'explainer' or 'story'")
            scenes = film.get("scenes") if isinstance(film.get("scenes"), list) else []
            if len(scenes) < 3: problems.append(f"{len(scenes)} scenes; three at least")
            seen = set()
            for i, s in enumerate(scenes, 1):
                s = s if isinstance(s, dict) else {}
                lack = [f for f in SCENE_FIELDS if not str(s.get(f, "")).strip()]
                if not (isinstance(s.get("seconds"), (int, float)) and s["seconds"] > 0): lack.append("seconds")
                if lack: problems.append(f"scene {i} lacks {', '.join(lack)}")
                sid = str(s.get("id", ""))
                if sid and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", sid): problems.append(f"scene {i} id {sid!r} is not lowercase-with-hyphens")
                if sid in seen: problems.append(f"scene id {sid!r} repeats")
                seen.add(sid)
        elif film is not None:
            problems.append("is not a JSON object")
        add("C3", "script", not problems, "; ".join(problems[:6]) if problems else f"{len(film['scenes'])} scenes, kind {film['kind']}")
        if isinstance(film, dict) and film.get("kind") == "explainer":
            facts = film.get("facts") if isinstance(film.get("facts"), list) else []
            bad = [i for i, f in enumerate(facts, 1) if not (isinstance(f, dict) and str(f.get("claim", "")).strip() and str(f.get("source", "")).strip())]
            unchecked = sum(1 for f in facts if isinstance(f, dict) and str(f.get("source", "")).strip().lower() == "check")
            add("C4", "facts", bool(facts) and not bad,
                "no facts listed" if not facts else (f"facts {bad[:5]} lack a claim or a source" if bad else f"{len(facts)} facts, {unchecked} marked check"))
        else:
            add("C4", "facts", True, "a story: no fact list needed" if isinstance(film, dict) else "no film script to read")

    add("C5", "captions", page.live, "" if page.live else "no aria-live region")

    if "speechSynthesis" in text:
        add("C6", "narration", has_button(r"narrat|voice|speak|read"), "" if has_button(r"narrat|voice|speak|read") else "the page speaks, but no button names the narration")
    else:
        add("C6", "narration", False, "no narration (speechSynthesis not used)", warn=True)

    sound_problems = []
    if page.autoplay: sound_problems.append("an autoplay attribute")
    if re.search(r"AudioContext", text) and not has_button(r"music|sound|score|audio"): sound_problems.append("music with no button that names it")
    add("C7", "sound-waits", not sound_problems, "; ".join(sound_problems))

    lacks = [n for n, p in (("previous", r"prev|back|⏮|◀"), ("play or pause", r"play|pause|⏯|▶|⏸"), ("next", r"next|forward|skip|⏭")) if not has_button(p)]
    add("C8", "controls", not lacks, "no button for " + ", ".join(lacks) if lacks else f"{len(page.buttons)} buttons")

    keys = re.search(r"""addEventListener\(\s*['"]key(down|up)['"]|onkey(down|up)\s*=""", text)
    add("C9", "keys", bool(keys), "" if keys else "no keydown or keyup listener")
    add("C10", "less-motion", "prefers-reduced-motion" in text, "" if "prefers-reduced-motion" in text else "prefers-reduced-motion is not used")
    hashes = re.search(r"location\.hash|hashchange", text)
    add("C11", "scene-links", bool(hashes), "" if hashes else "no location.hash: scenes have no address")
    add("C12", "size", len(raw) <= MAX_BYTES, f"{len(raw) // 1024} KB", warn=True)
    return {"file": path, "pass": not any(c["result"] == "fail" for c in out), "checks": out}


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or not os.path.isfile(args[0]):
        print(__doc__, file=sys.stderr); return 2
    result = check(args[0], strict="--strict" in argv)
    if "--json" in argv:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        mark = {"pass": "ok  ", "fail": "FAIL", "warn": "warn"}
        print(f"{os.path.basename(args[0])}: {'passes' if result['pass'] else 'fails'} the AI Films contract")
        for c in result["checks"]:
            print(f"  {mark[c['result']]} {c['id']:<4}{c['name']:<12}{c['detail']}")
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
