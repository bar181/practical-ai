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
               "caught fire", "hospital", "food poisoning", "sick after", "made me sick"],
    "legal": ["lawyer", "solicitor", "attorney", "sue ", "suing", "legal action", "to court", "in court", "court case",
              "trading standards", "discriminat", "harass"],
    "money or leaving": ["refund", "chargeback", "charged twice", "double charged", "fraud", "scam",
                         "stolen", "cancel", "cancelling", "canceling", "closing my account",
                         "never again", "switching to", "moving to another"],
    "privacy": ["password", "data breach", "leaked", "someone else's", "someone elses",
                "personal data", "my address was", "privacy"],
    "security": ["api key", "token", "secret", "credential", "plain text", "exposed", "vulnerab",
                 "security hole"],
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


def quote_in(quote, comment):
    """True when the quote appears word for word in the comment. A quote may drop words in the
    middle only with '...', and each piece must then appear in order."""
    q, c = norm(quote), norm(comment)
    if not q:
        return False
    pieces = [p.strip() for p in q.split("...") if p.strip()]
    if not pieces:
        return False
    at = 0
    for p in pieces:
        found = c.find(p, at)
        if found < 0:
            return False
        at = found + len(p)
    return True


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


def load(path):
    """Read a JSON file. A key repeated inside one object (for example a comment coded twice) is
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
        with open(path, encoding="utf-8") as f:
            data = json.load(f, object_pairs_hook=pairs)
    except (OSError, ValueError) as e:
        sys.exit(f"Cannot read {path}: {e}")
    if dupes and isinstance(data, dict):
        data[DUPLICATES] = dupes
    return data


def pct(n, total):
    """The share as a whole percent, rounded half up (2 of 16 is 13%), as people round."""
    return int(100 * n / total + 0.5) if total else 0
