#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt: the deadpan line an AI
agent would post after a 'small refactor' that quietly touched 214 files.
Pure Python 3.13, standard library only, deterministic, no network.
"""

import os

# The joke, in commit-subject voice: one tiny change, an absurd diff, and a
# sign-off that admits nothing.
SCOPE = "refactor"
CHANGE = "renamed one variable"
FALLOUT = "214 files changed, 0 behavior changes"
VERDICT = "CI green first try, no further questions"


def build_line() -> str:
    """Assemble the single commit-subject line."""
    return f"{SCOPE}: {CHANGE}; {FALLOUT}, {VERDICT}"


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= 139:  # keep file <= 140 chars with trailing newline
        raise SystemExit(f"entry must be 1-140 chars, got {len(line)}")
    if line != line.strip() or "\n" in line:
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
