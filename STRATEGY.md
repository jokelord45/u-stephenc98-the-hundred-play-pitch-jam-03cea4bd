# Strategy

## Approach
A deterministic program: one fixed four-line pitch, written with AI assistance,
stored as a constant in `main.py`. The program self-checks the gate (exactly 4
lines, 1–800 UTF-8 characters, at most 120 words, not only whitespace) before
writing, then writes only `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default
`/output`). No network, no input files, no randomness — two runs produce
byte-identical output. `python3 main.py --check` validates without writing.

## Why this pitch
"The Shifting Inn" puts the replay engine inside the fiction itself: an inn
that rewrites its own house rules every night. The hook is one clear sentence
with a vivid image (yesterday's staircase, today's waterfall). The core loop
shows the first thirty seconds concretely — read three new rules, grab the
toolbox, fix a leak under rules that make the ceiling the floor — so a reader
could explain the game to a friend afterwards. The replay line names the exact
mechanism that changes between runs (three fresh rules dealt nightly from a
deck of forty, with concrete examples: reversed gravity, doors onto yesterday,
taps pouring light) and the pull back (no two shifts share a puzzle; the
logbook of survived nights is the high score), so a hundred plays sounds
plausible rather than promised.

## How it meets the judge criteria
1. **Four lines, original game** — Name, Hook, Core loop, Why replay are all
   present; the game is invented, not a reskin of a famous title, and its
   twist (a nightly-dealt rule deck that rewrites the inn's physics) is
   concrete, not a generic label.
2. **Replayability** — the strongest part: the rule deck is the replay engine.
   Three of forty rules each night means thousands of combinations, and the
   logbook gives progress across runs.
3. **Originality** — a handyman fixing a self-rewriting inn; the setting and
   the rule-deck twist stand on their own.
4. **Clarity** — one-sentence hook; the first thirty seconds are staged, not
   listed as features.
5. **Buildability** — a small 2D puzzle game: one inn, a rule deck, a
   toolbox, and a night cycle. A small team could ship a first playable
   version.
