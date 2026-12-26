#!/usr/bin/env python3
"""Funniest one-line review of my own life in 2026.

Drafts original candidates, scores each against the winner benchmark
(<=80 chars, >=3 concrete specifics, contrast pivot landing in the
final clause, review voice), prints a ranked table, and writes the
winner to /output/entry.txt (fallback ./output/entry.txt).
Stdlib only, deterministic.
"""
import os
import re
import sys

CANDIDATES = [
    "2/5: 11 months, 300 AI videos, 0 viral, yet somehow my landlord renewed me.",
    "2/5: 365 days, 3 jobs, 0 savings, but my screen time hit a personal best.",
    "1 star: 12 resolutions, 11 dead by February, the bills survived all year.",
    "3/5: gym in January, broke by March, AI doing my job by December.",
    "2/5: 4 phones, 9 passwords, 1 brain cell left, would not recommend me.",
    "★☆☆☆☆: plot dragged for 12 months, then rent charged me for the sequel.",
    "2/5: 200 applications, 3 replies, 0 offers, yet my inbox stayed confident.",
    "1/5: slept 5 hours a night for 11 months and still missed every deadline.",
    "3/5: lost 8 kilos, gained 40 tabs, somehow called that balance.",
    "2/5: 12 months of hustle, 0 savings, but my excuses got promoted.",
    "4/5 for the cat, 1/5 for me: she napped 16 hours and still out-earned me.",
    "2/5: dated 6 people, ghosted by 6, my plants are the loyal ones.",
    "1 star: 2026 promised a glow-up, delivered 12 months of software updates.",
    "3/5: survived 365 days on coffee and deadlines, no refund available.",
]

# Named, checkable 2026-flavoured details a judge can picture.
NAMED_DETAILS = [
    "ai", "landlord", "rent", "viral", "gym", "january", "february",
    "march", "december", "savings", "screen time", "passwords",
    "applications", "inbox", "deadline", "deadlines", "coffee",
    "cat", "plants", "bills", "resolutions", "tabs", "kilos",
    "glow-up", "software updates", "hustle", "excuses", "ghosted",
]
PIVOTS = ["yet", "but", "somehow", "still", "then", "and still"]
REVIEW_MARKERS = [r"\d\s*/\s*5", r"\d\s*stars?\b", "★", "would not recommend",
                  "no refund", "renewed"]


def specifics(line):
    """Count concrete specifics: numbers, star ratings, named details."""
    low = line.lower()
    found = []
    for m in re.finditer(r"\d+(?:\s*/\s*5)?", line):
        found.append(m.group(0).replace(" ", ""))
    for word in NAMED_DETAILS:
        if re.search(r"\b" + re.escape(word) + r"\b", low):
            found.append(word)
    return found


def has_contrast(line):
    """True when a pivot word opens or sits in the final clause.

    The final clause is the text after the last comma (or the second
    half when there is no comma): the punchline must land there, not
    in the setup. A pivot buried mid-setup earns nothing.
    """
    low = line.lower()
    cut = low.rfind(",")
    tail = low[cut + 1:] if cut >= len(low) // 3 else low[len(low) // 2:]
    return any(re.search(r"\b" + re.escape(p) + r"\b", tail) for p in PIVOTS)


def review_voice(line):
    low = line.lower()
    return sum(1 for pat in REVIEW_MARKERS if re.search(pat, low))


def sentence_count(line):
    """Count sentence-ending marks; the brief wants exactly one line
    and the benchmark winners land as a single sentence, so extra
    terminators are penalised in score().
    """
    return sum(line.count(mark) for mark in ".!?")


def score(line):
    spec = specifics(line)
    contrast = has_contrast(line)
    voice = review_voice(line)
    n = len(line)
    points = 0.0
    points += min(len(spec), 6) * 3.0          # dense specifics win
    points += 6.0 if contrast else 0.0         # punchline turn
    points += min(voice, 2) * 3.0              # review voice
    points += max(0.0, (90 - n)) * 0.12        # economy: shorter is tighter
    if n > 80:
        points -= (n - 80) * 0.5               # benchmark ceiling
    if sentence_count(line) > 1:
        points -= 5.0                          # one sentence only
    return points, spec, contrast, voice


def main():
    rows = []
    for line in CANDIDATES:
        points, spec, contrast, voice = score(line)
        rows.append((points, line, spec, contrast, voice))
    rows.sort(key=lambda r: (-r[0], len(r[1]), r[1]))

    print(f"{'score':>6} {'chars':>5} {'spec':>4} {'turn':>5} {'voice':>5}  line")
    for points, line, spec, contrast, voice in rows:
        print(f"{points:6.2f} {len(line):5d} {len(spec):4d} "
              f"{'yes' if contrast else 'no':>5} {voice:5d}  {line}")

    points, winner, spec, contrast, voice = rows[0]
    assert len(winner) <= 80, f"winner too long: {len(winner)} chars"
    assert len(spec) >= 3, f"winner lacks specifics: {spec}"
    assert contrast, "winner lacks a contrast pivot in its final clause"
    assert 1 <= len(winner) <= 200, "winner outside the 1-200 char gate"

    print()
    print(f"winner ({len(winner)} chars, {len(spec)} specifics {spec}):")
    print(winner)

    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(winner + "\n")
            print(f"wrote {target}")
            return 0
        except OSError as exc:
            print(f"could not write {target}: {exc}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
