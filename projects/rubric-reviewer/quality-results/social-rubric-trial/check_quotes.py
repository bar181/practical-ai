# check_quotes.py WORK REVIEW [RUBRIC]: is every quote in the review really in the work?
import re, sys
squash = lambda s: " ".join(s.split())
work, review = (open(p, encoding="utf-8").read() for p in sys.argv[1:3])
rubric = squash(open(sys.argv[3], encoding="utf-8").read()) if len(sys.argv) > 3 else ""
quotes = [squash(q) for q in re.findall(r'["“]([^"”\n]*)["”]', review) if len(q) >= 8]
missing = [q for q in quotes if q not in squash(work) and q not in rubric]
print(f"{len(quotes) - len(missing)} of {len(quotes)} quotes found in the work or the rubric")
for q in missing:
    print("  not found:", q)
sys.exit(1 if missing else 0)
