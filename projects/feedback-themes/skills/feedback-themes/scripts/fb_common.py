"""Shared helpers for the Feedback themes scripts. Standard library only.

The digest format is described in ../references/digest-format.md.
"""
import json
import re
import sys
import unicodedata

FORMAT = "feedback-themes/1"
OTHER = "OTHER"    # the main theme of a comment that fits no theme
URGENT = "URGENT"  # the main theme of an urgent comment that fits no theme: shown once, in Act today
RESERVED = (OTHER, URGENT)

# Words that often mark a comment needing action today. A heuristic for warnings only: the
# checker asks a person to look, it never decides. Lower case; matched at the start of a word.
URGENT_WORDS = {
    "safety": ["injur", "hurt", "allerg", "anaphyla", "unsafe", "dangerous", "choking", "burned",
               "caught fire", "hospital", "food poisoning", "sick after", "made me sick", "overheat",
               "swollen", "bulging", "smoke", "sparks", "electric shock", "unconscious", "ambulance"],
    "legal": ["lawyer", "solicitor", "attorney", "sue ", "suing", "legal action", "to court", "in court", "court case",
              "trading standards", "discriminat", "harass"],
    "money or leaving": ["refund", "chargeback", "charged twice", "double charged", "fraud", "scam",
                         "stolen", "cancel", "cancelling", "canceling", "closing my account",
                         "never again", "switching to", "moving to another"],
    "privacy": ["password", "data breach", "leaked", "someone else's", "someone elses",
                "personal data", "my address was", "privacy", "medical record", "salary", "payslip"],
    "security": ["api key", "token", "secret", "credential", "plain text", "exposed", "vulnerab",
                 "security hole", "security code", "one-time code", "verification code"],
}

_TRANS = {
    "‘": "'", "’": "'", "‚": "'", "‛": "'",
    "“": '"', "”": '"', "„": '"', "‟": '"',
    "–": "-", "—": "-", "−": "-",
    "…": "...", " ": " ",
}


def norm(text):
    """Text as compared for a word-for-word quote: same letters, case kept; quotes, dashes,
    ellipses and runs of white space made uniform."""
    text = unicodedata.normalize("NFC", str(text))
    for a, b in _TRANS.items():
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def same(text):
    """norm(), with every quotation mark alike and "[...]" read as "...": a quote inside a quote is
    often written with the other mark."""
    return norm(text).replace('"', "'").replace("[...]", "...")


def quote_in(quote, comment):
    """True when the quote appears word for word in the comment. A quote may drop words in the
    middle only with '...', and each piece must then appear in order. A piece starts and ends at the
    edge of a word: "fault" is not a quote from "default"."""
    q, c = same(quote), same(comment)
    if not q:
        return False
    pieces = [p.strip() for p in q.split("...") if p.strip()]
    if not pieces:
        return False
    at = 0
    for p in pieces:
        edge = re.compile((r"(?<!\w)" if re.match(r"\w", p) else "") + re.escape(p)
                          + (r"(?!\w)" if re.search(r"\w$", p) else ""))
        m = edge.search(c, at)
        if not m:
            return False
        at = m.end()
    return True


NEGATIVE = re.compile(r"(?:\b(?:not|never|no|none|nobody|nothing|without|unless|if|cannot|(?:ca|do|did|does|is|was|were|wo|would|could|should|have|has|had|are)nt|hardly)|n't)\s+$", re.I)


def after_negative(quote, comment):
    """True when the quote starts straight after a word such as "not", "nobody" or "if", so it may say
    the opposite of the comment."""
    first = next((p.strip() for p in same(quote).split("...") if p.strip()), "")
    at = same(comment).find(first) if first else -1
    return at > 0 and bool(NEGATIVE.search(same(comment)[:at]))


DROPPED = re.compile(r"\b(?:not|never|no|none|nobody|nothing|without|unless|if|cannot|(?:ca|do|did|does|is|was|were|wo|would|could|should|have|has|had|are)nt|hardly)\b|n't\b", re.I)


def drops_negative(quote, comment):
    """True when the "..." in a quote stands for words that hold a "not", a "nobody" or an "if"."""
    q, c, at = same(quote), same(comment), 0
    for i, p in enumerate(x.strip() for x in q.split("...") if x.strip()):
        start = c.find(p, at)
        if start < 0:
            return False
        if i and DROPPED.search(c[at:start]):
            return True
        at = start + len(p)
    return False


def cut_warning(quote, comment):
    """Why a word-for-word quote may say the opposite of its comment, or None."""
    if not quote_in(quote, comment):
        return None
    if after_negative(quote, comment):
        return "starts straight after a negative"
    last = [p.strip() for p in same(quote).split("...") if p.strip()][-1]
    if re.match(r"[\s,]*(?:but )?(?:if|unless|except)\b", same(comment)[same(comment).rfind(last) + len(last):], re.I):
        return "stops just before an 'if'"
    return "leaves out a negative at the '...'" if drops_negative(quote, comment) else None


# Words in italics with a comment number: *words* (C4). Not bold.
_ITALIC = re.compile(r"(?<![*_\w])[*_]([^*_\"\u201c\u201d]+)[*_](?![*_\w])\s*[(\[](C\d+)\b")


def italic_quotes(line):
    """Every (words, comment id) written in italics with a number and no quotation marks."""
    return [(m.group(1).strip(), m.group(2)) for m in _ITALIC.finditer(line)]


# A quote with its comment number: "words" (C4), also in italics, in single marks, as [C4] or - C4,
# or with the number first: C4 "words".
_REF = r"[*_]{0,2}\s*(?:[(\[]|[-\u2013\u2014]\s*)(C\d+)\b"
_FIRST = re.compile(r"\b(C\d+):?\s*[\"\u201c]([^\"\u201c\u201d]+)[\"\u201d](?!" + _REF + ")")
_DOUBLE = re.compile(r"[\"\u201c](.+?)[\"\u201d]" + _REF)
_SINGLE = re.compile(r"(?<!\w)['\u2018](.+?)['\u2019]" + _REF)
_JOIN = re.compile(r"^[\s,;/&*_]*(?:and|\.\.\.|\u2026)?[\s,;/&*_]*$", re.I)


def numbered_quotes(line):
    """Every (words, comment id) on one line. Words may hold quotation marks of their own."""
    found = [(m.start(), m.group(1), m.group(2)) for m in _DOUBLE.finditer(line)]
    spans = [m.span() for m in _DOUBLE.finditer(line)]
    found += [(m.start(), m.group(1), m.group(2)) for m in _SINGLE.finditer(line)
              if not any(a <= m.start() < b for a, b in spans)]
    spans += [(i, i + len(q)) for i, q, _ in found]
    found += [(m.start(), m.group(2), m.group(1)) for m in _FIRST.finditer(line)
              if not any(a <= m.start(2) < b for a, b in spans)]
    out = []
    for _, words, cid in sorted(found):
        parts = re.split(r"[\"\u201c\u201d]", words)  # "a"; "b" (C5) is two quotes from C5
        joined = len(parts) > 1 and len(parts) % 2 and all(_JOIN.match(p) for p in parts[1::2])
        out += [(q.strip(" *_"), cid) for q in (parts[0::2] if joined else [words])]
    return out


def wrong_part(words, comment, prose=False):
    """None when the quoted words are in the comment; else the words. In prose, an earlier quote on the
    line that has no number of its own is left to loose_quotes()."""
    if quote_in(words, comment):
        return None
    parts = re.split(r"[\"\u201c\u201d]", words)
    if prose and len(parts) > 1 and len(parts) % 2 and quote_in(parts[-1], comment):
        return None
    return words


def loose_quotes(line, texts, at_least=3):
    """Words in double quotation marks, with no comment number, that are in no comment."""
    numbered = []
    for q, _ in numbered_quotes(line):
        if re.search(r"[\"\u201c\u201d]", q) and not any(quote_in(q, t) for t in texts):
            q = re.split(r"[\"\u201c\u201d]", q)[-1]  # an earlier quote on the line has no number of its own
        numbered.append(q)
    out = []
    for q in re.findall(r"[\"\u201c]([^\"\u201c\u201d]+)[\"\u201d]", line):
        if (len(q.split()) >= at_least and not any(q.strip(" *_") in n for n in numbered)
                and not any(quote_in(q.strip(" .,;:!?*_"), t) for t in texts)):
            out.append(q)
    return out


def options(argv, flags=(), valued=(), usage=""):
    """Split argv into (positional, options). An unknown option, or one without its value, stops with
    one line and exit 2, so a typing slip is never read as a pass."""
    args, opts, i = [], {}, 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            print(usage)
            sys.exit(0)
        if a in valued:
            if i + 1 >= len(argv):
                cannot_read(a, "this option needs a value")
            opts[a] = argv[i + 1]
            i += 1
        elif a in flags:
            opts[a] = True
        elif a.startswith("--"):
            cannot_read(a, f"not an option here. Options: {', '.join((*flags, *valued)) or 'none'}")
        else:
            args.append(a)
        i += 1
    return args, opts


def urgent_hits(text):
    """The urgent categories whose words appear in a comment, with the word that matched."""
    low = " " + norm(text).lower() + " "
    hits = []
    for cat, words in URGENT_WORDS.items():
        for w in words:
            if re.search(r"(?<![a-z])" + re.escape(w), low):
                hits.append((cat, w.strip()))
                break
    return hits


DUPLICATES = "__duplicate_keys__"


def cannot_read(path, why):
    """Stop with one line and exit 2: the input could not be read, so nothing was checked."""
    print(f"CANNOT READ {path}: {why}", file=sys.stderr)
    sys.exit(2)


def read_text(path):
    """A file's text, or standard input for "-"."""
    try:
        if path == "-":
            return sys.stdin.read()
        with open(path, encoding="utf-8-sig") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        cannot_read(path, getattr(e, "strerror", None) or e)


def load(path):
    """Read a JSON file, or standard input for "-". A key repeated inside one object (for example a comment coded twice) is
    kept in a list under DUPLICATES on the top-level object, because the JSON reader would
    otherwise keep the last one silently."""
    dupes = []

    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                dupes.append(k)
            out[k] = v
        return out

    try:
        data = json.loads(read_text(path), object_pairs_hook=pairs)
    except ValueError as e:
        cannot_read(path, e)
    if not isinstance(data, dict):
        cannot_read(path, "the file is not a JSON object")
    if dupes:
        data[DUPLICATES] = dupes
    return data


CLOSE = 2  # comments: another reading could move this many, so a lead this small is not a ranking


def close_behind(counts):
    """The themes one or two comments behind the largest, when nothing ties with it. counts: id to number
    of comments, without Other and Act today."""
    ranked = sorted(counts.values(), reverse=True)
    if len(ranked) < 2 or ranked[0] == ranked[1]:
        return []
    return [t for t, n in counts.items() if n and 0 < ranked[0] - n <= CLOSE]


def label(last, last_total, this, this_total, step=5, least=2):
    """new, gone, rising, falling or steady. Rising and falling need a move in the exact share of "step"
    points and of "least" comments' worth in the smaller period, so one comment never makes a trend."""
    if not last and this:
        return "new"
    if last and not this:
        return "gone"
    move = 100 * this / this_total - 100 * last / last_total
    if abs(move) < step - 1e-9 or abs(move) < 100 * least / min(last_total, this_total) - 1e-9:
        return "steady"
    return "rising" if move > 0 else "falling"


def moved(last, last_total, this, this_total, step=5, least=2):
    """label() for Other and Act today, which are never new or gone."""
    tiny = 1e-12
    return label(last or tiny, last_total, this or tiny, this_total, step, least)


def pct(n, total):
    """The share as a whole percent, rounded half up (2 of 16 is 13%), as people round."""
    return int(100 * n / total + 0.5) if total else 0
