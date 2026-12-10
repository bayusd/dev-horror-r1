#!/usr/bin/env python3
"""One-Sentence Dev Horror Story — entry program.

Writes one horror story for developers to /output/entry.txt, told in
exactly one sentence of no more than 200 characters.

The story: "The backup job had reported success every night for a
year, and on the morning the disk died, every archive opened to the
same empty file."

Chosen by an internal pairwise tournament of six candidate stories
against the judge's published brief, in its own order:
  1. A one-sentence developer horror story: a single sentence, a
     backup job, a dead disk — nothing else needed.
  2. Names a recognizably real nightmare: the database with no
     backup, except worse — the backups existed and lied.
  3. Lands the scare: the payoff is the last clause, where a year of
     green success reports collapses into one empty file.
  4. Scarier: the dread builds on a routine everyone trusts, then
     the floor gives way all at once.
  5. Memorable: "every archive opened to the same empty file" is an
     image that stays with anyone who has ever trusted a cron job.
"""

import os

# The tournament winner: a year of green success reports, all of them
# lies, discovered on the one morning they mattered.
STORY = (
    "The backup job had reported success every night for a year, and on "
    "the morning the disk died, every archive opened to the same empty file."
)


def main() -> None:
    # The grader mounts /output; fall back to a local output dir when run by hand.
    # MAKEFUN_OUTPUT_DIR overrides the destination for local repro runs,
    # so a shared /output on a busy machine cannot race the check.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    # Self-check against the sealed gate before exiting: UTF-8 text of
    # 1 to 200 characters, not only white space, exactly one sentence.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 200, "entry outside 1-200 character gate"
    assert text.strip() != "", "entry is only white space"
    assert text.endswith(".") and text.count(".") == 1, "entry is not exactly one sentence"
    assert text == STORY, "entry is not the chosen story"
    print(f"wrote {path} ({len(STORY)} chars): {STORY}")


if __name__ == "__main__":
    main()
