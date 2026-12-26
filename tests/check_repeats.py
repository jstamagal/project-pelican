#!/usr/bin/env python3
"""Fail when a prompt or genre repeats, or nearly repeats, another one.

Compares every line of single-line-prompts.txt and genres.txt with every other
line in its file, and with the retired lines in the matching cooked file.
Also fails on any other .txt file in the folder, such as a misnamed cooked list.
Usage: check_repeats.py [folder]    (default: the project folder)
"""
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

PREFIX = "Generate an SVG of "
FILES = [
    ("single-line-prompts.txt", "cooked-prompts.txt", "prompt"),
    ("genres.txt", "cooked-genres.txt", "genre"),
]
# Filler, counts and colors: sharing these does not make two ideas match.
COMMON = set(
    "generate svg pelican riding ride bicycle bike a an the of on in at to from by for "
    "with and or as its it is that while into style his her their who one two three male "
    "after red orange yellow green blue purple pink black white".split()
)
# Near repeat: (distinctive words shared, share of the shorter prompt they make up)
NEAR_RULES = [(3, 0.6), (4, 0.5)]
GENRE_RATIO = 0.85    # spelling similarity at which two genres are near repeats


@lru_cache(maxsize=None)
def words(text):
    """Lowercase words, without accents, punctuation, possessives or plural s."""
    text = unicodedata.normalize("NFKD", text.replace("\u2019", "'").casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    found = re.findall(r"\w+", re.sub(r"'s\b", "", text))
    return [w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
            for w in found]


@lru_cache(maxsize=None)
def distinctive(text):
    return frozenset(words(text)) - COMMON


def same_prompt(a, b):
    """"exact", "near" or None for two prompts."""
    wa, wb = words(a), words(b)
    if wa == wb:
        return "exact"
    da, db = distinctive(a), distinctive(b)
    if da and da == db:
        return "near"
    shared = len(da & db)
    if any(shared >= least and shared / min(len(da), len(db)) >= overlap
           for least, overlap in NEAR_RULES):
        return "near"
    return None


def same_genre(a, b):
    """"exact", "near" or None for two genres."""
    wa, wb = words(a), words(b)
    if wa == wb:
        return "exact"
    if sorted(wa) == sorted(wb):
        return "near"
    if SequenceMatcher(None, "".join(wa), "".join(wb)).ratio() >= GENRE_RATIO:
        return "near"
    return None


def read(path):
    return [(path.name, n, line.strip())
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)]


def check(folder):
    """Every problem in the lists of `folder`, as printable strings."""
    known = {name for live, cooked, _ in FILES for name in (live, cooked)}
    problems = [f"STRAY FILE {path.name}: not one of {', '.join(sorted(known))}"
                for path in sorted(folder.glob("*.txt")) if path.name not in known]
    for live_name, cooked_name, kind in FILES:
        live_path, cooked_path = folder / live_name, folder / cooked_name
        if not live_path.exists():
            problems.append(f"MISSING {live_name}")
            continue
        live = read(live_path)
        cooked = read(cooked_path) if cooked_path.exists() else []
        if not any(text for _, _, text in live):
            problems.append(f"EMPTY {live_name}")
        for name, n, text in live:
            if not text:
                problems.append(f"BLANK LINE {name}:{n}")
            elif kind == "prompt" and not text.startswith(PREFIX):
                problems.append(f"BAD START {name}:{n} must start with {PREFIX!r}: {text}")
        if kind == "prompt":
            problems += [f"GLUED LINE {name}:{n} holds more than one prompt: {text}"
                         for name, n, text in live + cooked if text.count(PREFIX.strip()) > 1]
        live = [x for x in live if x[2]]
        cooked = [x for x in cooked if x[2]]
        same = same_prompt if kind == "prompt" else same_genre
        for i, (name, n, text) in enumerate(live):
            for other_name, m, other in live[i + 1:] + cooked:
                verdict = same(text, other)
                if verdict:
                    problems.append(f"{verdict.upper()} REPEAT\n"
                                    f"    {name}:{n}: {text}\n"
                                    f"    {other_name}:{m}: {other}")
    return problems


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    problems = check(folder)
    print("\n".join(problems + [f"FAIL: {len(problems)} problem(s)"]) if problems
          else "OK: no repeats or near repeats")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
