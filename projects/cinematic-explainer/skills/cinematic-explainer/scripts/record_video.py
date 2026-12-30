#!/usr/bin/env python3
"""Record a cinematic explainer as a video, with captions, chapters, a poster and a checked record.

The video is the real page, played by its own player in Chromium, not a re-drawing of it. So every
mark the page shows stays in the film: "Not yet checked" on a stop, the draft line, the yardstick.
While it plays, the page logs when each stop arrives and what mark it shows. That log becomes the
captions, the chapters and a record, and a fixed set of rules (V1 to V8) checks the record against
the checker's verdict. A film that left a stop out, rushed one, hid an open figure or lost its
credits fails, and the command exits 1.

Usage:
  python3 record_video.py journey.json -o out/ [--draft] [--speed 1] [--size 1280x720]
  python3 record_video.py verify out/<name>.record.json journey.json

Writes, in out/:
  <name>.mp4            the film (H.264, or .webm when ffmpeg is missing)
  <name>.en.vtt         captions: each stop's narration, timed to when the stop was on screen
  <name>.chapters.vtt   one chapter per stop, named as the stop
  <name>-poster.jpg     the first stop, once it has settled
  <name>.record.json    when each stop was shown, the mark it showed, the checker's verdict, the rules

The film opens on the title card and ends on a credits card that lists every source a fact cites,
with the page's own tally of what is and is not checked. A journey with open facts is recorded only
with --draft, and then every frame carries a stamp: "DRAFT: N facts not yet checked".

Needs Python Playwright with Chromium; ffmpeg to trim the start and write H.264. The rules (verify)
need neither. Written for Python 3.9 or later; run on 3.13.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_explainer import build  # noqa: E402
from check_journey import check  # noqa: E402

SPEEDS = [1, 1.5, 2, 0.75]  # the stage's speed button cycles through these, in this order
TITLE_SECONDS = 3.0
CREDITS_SECONDS = 6.0  # at least; a long list is shown in pages of CREDITS_PAGE_SECONDS each
CREDITS_PAGE_SECONDS = 4.0
MARK = re.compile(r"^\d+ figures? not yet checked$")  # the stage's pill, word for word
MIN_SHARE = 0.8  # V3: a stop must stay on screen for at least this share of the stage's own dwell
CUE_WORDS = 14   # captions: at most this many words a cue

# Shown only while recording: the player's buttons go (a film cannot be clicked); what a viewer
# reads stays, including the facts button with its "not yet checked" pill and the tally line.
REC_CSS = """
.controls,.chips,#keys,.intro .go{display:none!important}
*{cursor:none!important}
.intro{background:var(--bg,#0b0f14)!important;backdrop-filter:none!important}
body.rec-burn #caption{display:none!important}
body.rec-burn .app{padding-bottom:96px}
#rec-stamp{position:fixed;top:10px;right:12px;z-index:9;padding:6px 12px;border-radius:999px;
  font:700 14px/1.2 system-ui,sans-serif;background:#ffcc4d;color:#1a1300;letter-spacing:.02em}
#rec-credits{position:fixed;inset:0;z-index:8;background:var(--bg,#0b0f14);color:var(--ink,#e8eef5);
  padding:42px 56px;font:15px/1.45 system-ui,sans-serif;overflow:hidden}
#rec-credits h2{margin:0 0 6px;font-size:28px}
#rec-credits .t{color:var(--mute,#9aa7b4);margin:0 0 18px}
#rec-credits ol{columns:2;column-gap:40px;margin:0;padding-left:34px;font-size:14px;max-height:calc(100vh - 170px);overflow:hidden}
#rec-credits li{break-inside:avoid;margin:0 0 7px}
#rec-credits li.off{display:none}
#rec-credits .pg{position:absolute;right:56px;bottom:28px;color:var(--mute,#9aa7b4)}
#rec-credits small{color:var(--mute,#9aa7b4)}
"""

# Runs in the page before the player is touched: logs each stop as it arrives. The stage writes the
# aria-live line once per stop, after the card, the facts button and the address are up to date.
WATCH_JS = """
() => {
  window.__rec = [];
  const live = document.getElementById('live');
  const note = () => {
    const pill = document.querySelector('#factbtn .pill.open');
    window.__rec.push({t: Date.now(), id: decodeURIComponent(location.hash.slice(1)),
      name: document.getElementById('stopname').textContent,
      mark: pill ? pill.textContent : '',
      stampText: (document.getElementById('rec-stamp') || {}).textContent || '',
      stamp: (() => { const d = document.getElementById('rec-stamp'); if (!d) return false; const b = d.getBoundingClientRect();
        const top = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2);
        return b.width > 0 && b.top >= 0 && b.bottom <= innerHeight && !!top && d.contains(top); })(),
      compare: document.getElementById('compare').textContent});
  };
  new MutationObserver(note).observe(live, {childList: true, characterData: true, subtree: true});
  note();  // the first stop is already painted, under the title card
}
"""


def dwell_seconds(stop: dict, speed: float) -> float:
    """The stage's own time on a stop (dwell() in stage.html): narration words / 2.6 + 2.5, 5 to 16 s."""
    words = len(str(stop.get("narration") or "").split())
    return min(16.0, max(5.0, words / 2.6 + 2.5)) / speed


def stamp_text(open_checks: int) -> str:
    """The draft stamp's words. open_checks counts facts held open, not figures on screen (the tally counts those)."""
    return f"DRAFT: {open_checks} fact{'s' if open_checks != 1 else ''} not yet checked"


def is_yardstick(journey: dict, k: int) -> bool:
    """The stage writes "About the same as <yardstick>", with no figure to check, when a stop's value is the yardstick's."""
    y, v = journey.get("yardstick") or {}, journey["stops"][k].get("value")
    try:
        return bool(y) and abs(math.log10(float(v) / float(y["value"]))) < 0.05
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        return False


def cited_sources(journey: dict) -> list[str]:
    seen: list[str] = []
    for stop in journey.get("stops", []):
        for fact in stop.get("facts", []) or []:
            key = fact.get("source")
            if key and key != "[check]" and key in (journey.get("sources") or {}) and key not in seen:
                seen.append(key)
    return seen


def narration(journey: dict, k: int) -> str:
    stops = journey["stops"]
    text = str(stops[k].get("narration") or "").strip()
    if k == len(stops) - 1 and journey.get("closing"):
        text = (text + " " + str(journey["closing"]).strip()).strip()
    return text


def chunks(text: str, limit: int = CUE_WORDS) -> list[str]:
    """Split narration into cues: at sentence ends first, then at most `limit` words a cue."""
    out: list[str] = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        words = sentence.split()
        while words:
            n = len(words) if len(words) <= limit else min(limit, (len(words) + 1) // 2)
            out.append(" ".join(words[:n]))
            words = words[n:]
    return [c for c in out if c]


def stamp(seconds: float) -> str:
    ms = max(0, int(round(seconds * 1000)))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}.{ms % 1000:03d}"


def captions(journey: dict, shown: list[dict]) -> str:
    """WebVTT captions: each stop's narration, cut into cues spread over its time on screen by words."""
    lines = ["WEBVTT", ""]
    for k, row in enumerate(shown):
        parts = chunks(narration(journey, k))
        total = sum(len(p.split()) for p in parts) or 1
        t = row["start"]
        span = row["end"] - row["start"]
        for p in parts:
            end = t + span * len(p.split()) / total
            lines += [f"{stamp(t)} --> {stamp(end)}", p, ""]
            t = end
    return "\n".join(lines)


def chapters(shown: list[dict]) -> str:
    lines = ["WEBVTT", ""]
    for k, row in enumerate(shown):
        lines += [f"{k + 1}", f"{stamp(row['start'])} --> {stamp(row['end'])}", f"{k + 1}. {row['name']}", ""]
    return "\n".join(lines)


def parse_vtt(text: str) -> list[tuple[float, float, str]]:
    cues, lines = [], text.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"(?:(\d+):)?(\d\d):(\d\d)\.(\d{3})\s*-->\s*(?:(\d+):)?(\d\d):(\d\d)\.(\d{3})", line.strip())
        if m:
            g = [int(x or 0) for x in m.groups()]
            a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
            b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
            body = []
            for nxt in lines[i + 1:]:
                if not nxt.strip():
                    break
                body.append(nxt.strip())
            cues.append((a, b, " ".join(body)))
    return cues


def sha(data: bytes | str) -> str:
    return hashlib.sha256(data.encode("utf-8") if isinstance(data, str) else data).hexdigest()


def journey_hash(journey: dict) -> str:
    """The journey as data, so a film made from an older version of it is caught (V7)."""
    return sha(json.dumps(journey, sort_keys=True, ensure_ascii=False, separators=(",", ":")))


def verify(record: dict, journey: dict, result: dict, out_dir: Path | None = None, base: Path | None = None) -> list[dict]:
    """Rules V1 to V8: the same verdict every time from the record, the journey and the checker."""
    errs: list[dict] = []
    add = lambda rule, msg: errs.append({"rule": rule, "message": msg})  # noqa: E731
    stops = journey.get("stops", [])
    shown = record.get("stops", [])
    ids = [s.get("id") for s in stops]
    try:
        speed = float(record.get("speed", 1))
    except (TypeError, ValueError):
        speed = 0.0
    # V1: every stop, once, in the journey's order.
    if [r.get("id") for r in shown] != ids:
        missing = [i for i in ids if i not in [r.get("id") for r in shown]]
        add("V1", f"the film shows {len(shown)} stops; the journey has {len(ids)}"
            + (f"; missing: {', '.join(missing)}" if missing else "; not in the journey's order, or shown twice"))
    # V2: the times run forward with no gap and no overlap, inside the film.
    t = record.get("title_end", 0)
    for r in shown:
        if abs(r.get("start", -1) - t) > 0.75 or r.get("end", 0) <= r.get("start", 0):
            add("V2", f"stop {r.get('id')} runs {r.get('start')} to {r.get('end')}; expected to start near {round(t, 2)}")
        t = r.get("end", t)
    last = t
    if record.get("seconds", 0) + 0.01 < t:
        add("V2", f"the stops run to {round(t, 2)} s, past the film's end at {record.get('seconds')} s")
    # V3: no stop rushed: at least MIN_SHARE of the stage's own dwell, at a speed the stage offers.
    if speed not in SPEEDS:
        add("V3", f"speed {record.get('speed')} is not one the stage offers ({', '.join(str(x) for x in SPEEDS)})")
        speed = 1.0
    by_id = {s.get("id"): s for s in stops}
    for r in shown:
        s = by_id.get(r.get("id"))
        if s is None:
            continue
        need = dwell_seconds(s, speed) * MIN_SHARE
        if r.get("end", 0) - r.get("start", 0) < need:
            add("V3", f"stop {r.get('id')} was on screen {round(r['end'] - r['start'], 2)} s; it needs {round(need, 2)} s to be read")
    # V4: the film shows "not yet checked" exactly where the checker does: the facts pill on a stop that
    # shows a figure only an open fact gives, and the ratio line on a stop whose value is open.
    figs, vals = set(result.get("open_figure_stops", [])), set(result.get("open_value_stops", []))
    vals -= {k for k in range(len(stops)) if is_yardstick(journey, k)}  # "About the same as you" claims nothing
    for k, r in enumerate(shown):
        mark = str(r.get("mark") or "")
        ratio = "not yet checked" in str(r.get("compare", ""))
        if k in figs and not MARK.match(mark):
            add("V4", f"stop {r.get('id')} shows an open figure, and the film did not show its 'not yet checked' mark")
        if k not in figs and mark:
            add("V4", f"stop {r.get('id')} showed '{mark}' but the checker holds no figure on it open")
        if k in vals and not ratio:
            add("V4", f"stop {r.get('id')} has an open value, and its ratio line did not say 'not yet checked'")
        if k not in vals and ratio:
            add("V4", f"stop {r.get('id')}'s ratio line says 'not yet checked' but the checker holds its value checked")
    # V5: a film of a journey with open facts is a draft, its stamp visible on every stop; a checked one is not.
    if result.get("open_checks"):
        if not record.get("draft"):
            add("V5", f"the journey has {result['open_checks']} open item(s); the film must be recorded with --draft")
        for r in shown:
            if r.get("stamp") != stamp_text(result["open_checks"]):
                add("V5", f"stop {r.get('id')} was shown without the stamp '{stamp_text(result['open_checks'])}' in view"
                    + (f" (it said '{r.get('stamp')}')" if r.get("stamp") else ""))
    elif record.get("draft") or any(r.get("stamp") for r in shown):
        add("V5", "the journey has no open items, and the film is stamped as a draft")
    # V6: after the last stop and inside the film, credits that list every source a fact cites, each
    # page long enough to read; a long list goes in pages, and a page lists only what was in view.
    want = set(cited_sources(journey))
    credits = record.get("credits", {})
    pages = credits.get("pages") or [credits]
    got = {x for pg in pages for x in pg.get("sources", [])}
    if want - got:
        add("V6", f"the credits leave out source(s): {', '.join(sorted(want - got))}")
    for n, pg in enumerate(pages, 1):
        if pg.get("end", 0) - pg.get("start", 0) < 3 - 0.01:
            add("V6", f"credits page {n} is on screen for less than 3 seconds")
    if credits.get("start", -1) < last - 0.01 or credits.get("end", 0) > record.get("seconds", 0) + 0.01:
        add("V6", f"the credits run {credits.get('start')} to {credits.get('end')} s; they must follow the last stop and end inside the film")
    # V7: the record agrees with the checker and with this version of the journey and its page.
    rc = record.get("checker", {})
    for key in ("ok", "figures", "sourced", "open_checks", "quiz"):
        if rc.get(key) != result.get(key):
            add("V7", f"the record says {key} = {rc.get(key)}; the checker says {result.get(key)}")
    hashes = record.get("hashes") or {}
    if hashes.get("journey") != journey_hash(journey):
        add("V7", "the film was made from another version of the journey: record it again")
    if base is not None:
        page, _ = build(journey, base, draft=bool(record.get("draft")))
        if page is not None and hashes.get("page") != sha(page):
            add("V7", "the film was made from another version of the page (the stage or the journey changed): record it again")
    # V8: the files are there and are the ones the record names.
    if out_dir is not None:
        video = out_dir / str(record.get("video", ""))
        if not record.get("video") or not video.is_file() or video.stat().st_size == 0:
            add("V8", f"the video {record.get('video')} is missing or empty")
        else:
            if hashes.get("video") != sha(video.read_bytes()):
                add("V8", f"the video {video.name} is not the one this record was made with")
            seconds = probe_seconds(video)
            if seconds is None:
                add("V8", "ffprobe is not installed, so the film's length cannot be checked")
            elif abs(seconds - record.get("seconds", 0)) > 1.5:
                add("V8", f"the video runs {round(seconds, 2)} s; the record says {record.get('seconds')} s")
        cap = out_dir / str(record.get("captions", ""))
        if not cap.is_file():
            add("V8", f"the captions {record.get('captions')} are missing")
        else:
            text = cap.read_text(encoding="utf-8")
            if hashes.get("captions") != sha(text):
                add("V8", "the caption file is not the one this film was made with (burnt in, or written beside it)")
            cues = parse_vtt(text)
            inside = lambda c: any(c[0] >= r["start"] - 0.01 and c[1] <= r["end"] + 0.01 for r in shown)  # noqa: E731
            for c in cues:
                if not inside(c):
                    add("V8", f"a caption at {stamp(c[0])} is outside every stop: '{c[2][:60]}'")
            for k, r in enumerate(shown[:len(stops)]):
                said = " ".join(c[2] for c in cues if c[0] >= r["start"] - 0.01 and c[1] <= r["end"] + 0.01)
                if said.split() != narration(journey, k).split():
                    add("V8", f"the captions for stop {r.get('id')} do not match its narration word for word")
        chap = out_dir / str(record.get("chapters") or "")
        if not record.get("chapters") or not chap.is_file():
            add("V8", f"the chapters {record.get('chapters')} are missing")
        else:
            got_ch = parse_vtt(chap.read_text(encoding="utf-8")) if chap.is_file() else []
            want_ch = [(r["start"], r["end"], f"{k + 1}. {r['name']}") for k, r in enumerate(shown)]
            if len(got_ch) != len(want_ch) or any(abs(g[0] - w[0]) > 0.01 or abs(g[1] - w[1]) > 0.01 or g[2] != w[2]
                                                  for g, w in zip(got_ch, want_ch)):
                add("V8", f"the chapters {record.get('chapters')} do not match the stops as shown")
    return errs


def probe_seconds(path: Path) -> float | None:
    if not shutil.which("ffprobe"):
        return None
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                             capture_output=True, text=True, timeout=60).stdout.strip()
        return float(out)
    except (ValueError, subprocess.SubprocessError, OSError):
        return None


CREDITS_JS = """([title, tally, note, items]) => {
    const box = document.createElement('section'); box.id = 'rec-credits';
    const h = document.createElement('h2'); h.textContent = 'Sources'; box.appendChild(h);
    const t = document.createElement('p'); t.className = 't'; t.textContent = [title, tally, note].filter(Boolean).join(' · '); box.appendChild(t);
    const ol = document.createElement('ol');
    items.forEach((it, k) => { const li = document.createElement('li'); li.value = k + 1; li.dataset.key = it.key; li.textContent = it.title + ' ';
      const sm = document.createElement('small'); sm.textContent = it.where; li.appendChild(sm); ol.appendChild(li); });
    box.appendChild(ol); const pg = document.createElement('span'); pg.className = 'pg'; box.appendChild(pg); document.body.appendChild(box);
    const lis = [...ol.children];
    const seen = () => { const o = ol.getBoundingClientRect();
      return lis.filter(li => { if (li.classList.contains('off')) return false; const b = li.getBoundingClientRect();
        return b.width > 0 && b.top >= o.top - 1 && b.bottom <= o.bottom + 1 && b.left >= o.left - 1 && b.right <= o.right + 1 && b.right <= innerWidth; }); };
    // Pages: as many whole entries as are in view, then the next page starts where that one stopped.
    const pages = []; let start = 0;
    while (start < lis.length) { lis.forEach((li, k) => li.classList.toggle('off', k < start)); const v = seen().length || 1; pages.push([start, start + v]); start += v; }
    window.__credits = (p) => { const [a, b] = pages[p]; lis.forEach((li, k) => li.classList.toggle('off', k < a || k >= b));
      pg.textContent = pages.length > 1 ? `${p + 1} of ${pages.length}` : ''; return seen().map(li => li.dataset.key); };
    return pages.length; }"""

# Burnt-in captions: the same WebVTT file the rules check, drawn by libass in a box near the bottom.
BURN_STYLE = ("FontName=Inter,FontSize=13,PrimaryColour=&H00FFFFFF,BackColour=&H66000000,"
              "BorderStyle=4,Outline=0,Shadow=0,MarginV=14,MarginL=40,MarginR=40")


def record_film(journey: dict, base: Path, out: Path, name: str, draft: bool, speed: float,
                size: tuple[int, int], log=print, burn: bool = True) -> tuple[dict | None, dict, list[dict]]:
    page, result = build(journey, base, draft=draft)
    if page is None:
        return None, result, []
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise SystemExit("Recording needs Python Playwright with Chromium: pip install playwright && playwright install chromium")
    out.mkdir(parents=True, exist_ok=True)
    stops = journey["stops"]
    ffmpeg = shutil.which("ffmpeg")
    burn = bool(burn and ffmpeg)
    with tempfile.TemporaryDirectory() as tmp_name:
        tmp = Path(tmp_name)
        html_path = tmp / "explainer.html"
        html_path.write_text(page, encoding="utf-8")
        open_n = result.get("open_checks", 0)
        expected = sum(dwell_seconds(s, speed) for s in stops) + TITLE_SECONDS + CREDITS_SECONDS
        log(f"Recording {len(stops)} stops, about {round(expected)} s of film.")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            ctx = browser.new_context(viewport={"width": size[0], "height": size[1]},
                                      record_video_dir=str(tmp / "raw"), record_video_size={"width": size[0], "height": size[1]})
            created = time.time() * 1000  # the raw video starts when the page is made
            pg = ctx.new_page()
            pg.goto(html_path.as_uri())
            pg.add_style_tag(content=REC_CSS)
            if burn:
                pg.evaluate("document.body.classList.add('rec-burn')")  # the burnt captions replace the typed line
            # A film has no quiz to take: the tally drops its quiz count and keeps what is and is not checked.
            pg.evaluate("const t = document.getElementById('tally'); t.textContent = t.textContent.replace(/ · \\d+ quiz questions, each answer traced/, '')")
            if draft and open_n:
                pg.evaluate("t => { const d = document.createElement('div'); d.id = 'rec-stamp'; d.textContent = t; document.body.appendChild(d); }",
                            stamp_text(open_n))
            pg.evaluate(WATCH_JS)
            for _ in range(SPEEDS.index(speed)):
                pg.evaluate("document.getElementById('speed').click()")
            pg.wait_for_timeout(300)
            t_title = pg.evaluate("Date.now()")
            pg.wait_for_timeout(int(TITLE_SECONDS * 1000))
            t_play = pg.evaluate("Date.now()")
            pg.evaluate("document.getElementById('introPlay').click()")
            pg.wait_for_function("document.getElementById('play').getAttribute('aria-pressed') === 'false' && "
                                 "location.hash === '#' + " + json.dumps(stops[-1]["id"]),
                                 timeout=int((expected + 60) * 1000), polling=50)
            t_last = pg.evaluate("Date.now()")
            used = cited_sources(journey)
            src = journey.get("sources") or {}
            items = [{"key": k, "title": str(src[k].get("title", k)),
                      "where": str(src[k].get("url") or src[k].get("file") or src[k].get("said") or "")} for k in used]
            n_pages = pg.evaluate(CREDITS_JS, [journey.get("title", ""), pg.evaluate("document.getElementById('tally').textContent"),
                                               pg.evaluate("document.getElementById('note').textContent"), items])
            each = CREDITS_SECONDS if n_pages == 1 else CREDITS_PAGE_SECONDS
            page_rows = []
            for n in range(n_pages):
                keys = pg.evaluate(f"window.__credits({n})")
                t0 = pg.evaluate("Date.now()")
                pg.wait_for_timeout(int(each * 1000))
                page_rows.append({"start": t0, "end": pg.evaluate("Date.now()"), "sources": keys})
            t_end = page_rows[-1]["end"]
            log_rows = pg.evaluate("window.__rec")
            pg.goto("about:blank")  # stop the player before the video is closed
            raw = Path(pg.video.path())
            ctx.close()
            browser.close()
        # The stop log: the first entry for each new stop.
        shown: list[dict] = []
        for r in log_rows:
            if not shown or shown[-1]["id"] != r["id"]:
                shown.append(dict(r))
        if shown:
            shown[0]["t"] = t_play  # the first stop counts from the moment the title card closes
        cut = (t_title - created) / 1000 if ffmpeg else 0.0
        offset = t_title if ffmpeg else created
        sec = lambda ms: round((ms - offset) / 1000, 3)  # noqa: E731
        rows = []
        for k, r in enumerate(shown):
            end = shown[k + 1]["t"] if k + 1 < len(shown) else t_last
            rows.append({"id": r["id"], "name": r["name"], "start": sec(r["t"]), "end": sec(end),
                         "mark": r["mark"], "compare": r["compare"], "stamp": r["stamp"] and r["stampText"]})
        cap_text = captions(journey, rows)
        (out / f"{name}.en.vtt").write_text(cap_text, encoding="utf-8")
        (out / f"{name}.chapters.vtt").write_text(chapters(rows), encoding="utf-8")
        ext = "mp4" if ffmpeg else "webm"
        video = out / f"{name}.{ext}"
        if ffmpeg:
            vf = []
            if burn:
                (tmp / "c.vtt").write_text(cap_text, encoding="utf-8")
                vf = ["-vf", f"subtitles=filename={tmp / 'c.vtt'}:force_style='{BURN_STYLE}'"]
            subprocess.run([ffmpeg, "-y", "-v", "error", "-ss", f"{cut:.3f}", "-i", str(raw), "-t", f"{(t_end - t_title) / 1000:.3f}",
                            *vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart", "-an", str(video)], check=True)
        else:
            shutil.copyfile(raw, video)
            log("ffmpeg not found: kept the raw WebM, untrimmed, with no captions burnt in; the times count from the page opening.")
    record = {
        "journey": journey.get("title", ""),
        "made": dt.date.today().isoformat(),
        "tool": "record_video.py",
        "video": video.name,
        "captions": f"{name}.en.vtt",
        "chapters": f"{name}.chapters.vtt",
        "poster": f"{name}-poster.jpg",
        "size": list(size),
        "speed": speed,
        "burned": burn,
        "draft": bool(draft and result.get("open_checks")),
        "title_end": sec(t_play),
        "seconds": sec(t_end),
        "checker": {k: result.get(k) for k in ("ok", "stops", "figures", "sourced", "open_checks", "quiz")},
        "stops": rows,
        "credits": {"start": sec(page_rows[0]["start"]), "end": sec(t_end),
                    "pages": [{"start": sec(x["start"]), "end": sec(x["end"]), "sources": x["sources"]} for x in page_rows]},
        "hashes": {"journey": journey_hash(journey), "page": sha(page), "video": sha(video.read_bytes()), "captions": sha(cap_text)},
    }
    if ffmpeg and rows:
        at = min(rows[0]["end"] - 0.2, rows[0]["start"] + 2.5)
        subprocess.run([ffmpeg, "-y", "-v", "error", "-ss", f"{at:.2f}", "-i", str(video), "-frames:v", "1", "-q:v", "4",
                        str(out / record["poster"])], check=False)
    errs = verify(record, journey, result, out, base)
    record["rules"] = {"ok": not errs, "checked": "V1 to V8", "errors": errs}
    (out / f"{name}.record.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return record, result, errs


def summary(record: dict, errs: list[dict]) -> str:
    lines = [f"Film: {record['video']}, {record['seconds']} s, {len(record['stops'])} stops"
             + (", DRAFT" if record.get("draft") else "")]
    marked = [r["id"] for r in record["stops"] if r.get("mark")]
    if marked:
        lines.append(f"Stops shown with a 'not yet checked' mark: {len(marked)}")
    pages = record["credits"].get("pages") or [record["credits"]]
    n_src = len({x for pg in pages for x in pg.get("sources", [])})
    lines.append(f"Credits: {n_src} source{'s' if n_src != 1 else ''}, {len(pages)} page{'s' if len(pages) != 1 else ''}")
    lines.append("Rules V1 to V8: " + ("pass" if not errs else f"{len(errs)} failed"))
    lines += [f"  {e['rule']}: {e['message']}" for e in errs]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if argv and argv[0] == "verify":
        parser = argparse.ArgumentParser(prog="record_video.py verify", description="Check a film's record against its journey (V1 to V8).")
        parser.add_argument("record", type=Path)
        parser.add_argument("journey", type=Path)
        parser.add_argument("--json", action="store_true")
        args = parser.parse_args(argv[1:])
        try:
            record = json.loads(args.record.read_text(encoding="utf-8"))
            journey = json.loads(args.journey.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"Cannot read: {e}", file=sys.stderr)
            return 2
        errs = verify(record, journey, check(journey, args.journey.parent), args.record.parent, args.journey.parent)
        print(json.dumps({"ok": not errs, "errors": errs}, indent=2) if args.json else summary(record, errs))
        return 0 if not errs else 1
    parser = argparse.ArgumentParser(description="Record a cinematic explainer as a video with captions, chapters and a checked record.")
    parser.add_argument("journey", type=Path)
    parser.add_argument("-o", "--out", type=Path, required=True, help="the folder to write the film and its files to")
    parser.add_argument("--name", help="the files' name; default: the journey's folder name")
    parser.add_argument("--draft", action="store_true", help="record a journey with open facts; every frame says DRAFT")
    parser.add_argument("--speed", type=float, default=1, choices=SPEEDS, help="the stage's playback speed")
    parser.add_argument("--size", default="1280x720", help="width x height, default 1280x720")
    parser.add_argument("--no-burn", action="store_true", help="leave the captions out of the picture (they stay in the .vtt file)")
    args = parser.parse_args(argv)
    try:
        journey = json.loads(args.journey.read_text(encoding="utf-8"))
        w, h = (int(x) for x in args.size.lower().split("x"))
    except (OSError, json.JSONDecodeError, ValueError) as e:
        print(f"Cannot read the journey or the size: {e}", file=sys.stderr)
        return 2
    name = args.name or args.journey.resolve().parent.name
    record, result, errs = record_film(journey, args.journey.parent, args.out, name, args.draft, args.speed, (w, h),
                                       log=lambda m: print(m, file=sys.stderr), burn=not args.no_burn)
    if record is None:
        why = "fix the checker's errors" if not result["ok"] else f"{result['open_checks']} fact(s) are open: check them, or record with --draft"
        print(f"Not recorded: {why}.", file=sys.stderr)
        return 1
    print(summary(record, errs))
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
