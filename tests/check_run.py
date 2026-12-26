#!/usr/bin/env python3
"""Check that a refresh run is whole, by comparing the lists with the last commit.

Run it before committing. It fails until the run has retired and added the right
number of lines, and when a line was dropped from a cooked file.
Usage: check_run.py [folder]    (default: the project folder)
"""
import subprocess
import sys
from collections import Counter
from pathlib import Path

# live file, cooked file, lines retired per run, lines added per run
RUN = [
    ("single-line-prompts.txt", "cooked-prompts.txt", 20, 50),
    ("genres.txt", "cooked-genres.txt", 5, 10),
]


def now(folder, name):
    path = folder / name
    return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def before(folder, name):
    """The file's lines in the last commit; none if it was not there yet."""
    listed = subprocess.run(["git", "ls-tree", "--name-only", "HEAD", name], cwd=folder,
                            check=True, capture_output=True, text=True).stdout
    if not listed.strip():
        return []
    return subprocess.run(["git", "show", f"HEAD:./{name}"], cwd=folder, check=True,
                          capture_output=True, encoding="utf-8").stdout.splitlines()


def check(folder):
    problems = []
    for live, cooked, retire, add in RUN:
        old_live, new_live = before(folder, live), now(folder, live)
        old_cooked, new_cooked = before(folder, cooked), now(folder, cooked)
        lost = Counter(old_cooked) - Counter(new_cooked)
        problems += [f"{cooked}: lost a retired line: {line}" for line in lost]
        for name, old, new, change in [(live, old_live, new_live, add - retire),
                                       (cooked, old_cooked, new_cooked, retire)]:
            if len(new) != len(old) + change:
                problems.append(f"{name}: has {len(new)} lines, a whole run ends at "
                                f"{len(old) + change} (was {len(old)})")
        fresh = sum((Counter(new_live) - Counter(old_live)).values())
        if fresh < add:
            problems.append(f"{live}: {fresh} new lines, a whole run adds {add}")
    return problems


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    problems = check(folder)
    print("\n".join(problems + ["FAIL: this run is not whole"]) if problems
          else "OK: this run is whole")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
