"""Write one four-line pitch for an original, replayable game idea.

Reads no input, uses no network. Writes the pitch to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

PITCH = """Name: The Shifting Inn
Hook: You are the handyman of an inn that rewrites its own house rules every night, so the staircase you climbed yesterday might be a waterfall today.
Core loop: Read tonight's three new rules on the chalkboard, grab your toolbox, and fix your first leak before the guests wake, starting with a ceiling that is now the floor.
Why replay: Every night deals three fresh rules from a deck of forty, reversed gravity, doors that open onto yesterday, taps that pour light, so no two shifts share a puzzle, and your logbook of survived nights becomes the high score.
"""


def validate(text: str) -> tuple[int, int, int]:
    """Check the pitch against the gate; return (chars, words, lines)."""
    if not (1 <= len(text) <= 800):
        raise SystemExit(f"pitch is {len(text)} chars, must be 1-800")
    if not text.strip():
        raise SystemExit("pitch is only whitespace")
    lines = text.strip().split("\n")
    if len(lines) != 4:
        raise SystemExit(f"pitch is {len(lines)} lines, must be exactly 4")
    words = text.split()
    if len(words) > 120:
        raise SystemExit(f"pitch is {len(words)} words, must be at most 120")
    return len(text), len(words), len(lines)


def main() -> None:
    text = PITCH.strip() + "\n"
    chars, words, lines = validate(text)
    if "--check" in sys.argv[1:]:
        print(f"pitch OK ({chars} chars, {words} words, {lines} lines)")
        return
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({chars} chars, {words} words, {lines} lines)")


if __name__ == "__main__":
    main()
