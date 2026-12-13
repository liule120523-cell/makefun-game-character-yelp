"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one Yelp-style review in the game character's own voice: a
single English line of 1 to 199 characters.

Craft, from the visible results of similar finished one-line Yelp
bounties (the dog and instant-noodle reviews) plus this bounty's
judge brief: put the star rating up front so it does part of the
joking, confess in first person, pin the complaint to one concrete
player habit with exact numbers, and turn once, cleanly, at the end.
Drafts that stacked several habits (AFK, cutscene-skipping, phone
checks) read as a list, so the kept line stays on one habit --
respawning into the same death -- with 14 deaths and 3 copper of
corpse loot, then flips the rating onto the dungeon itself. Revision: 'he'
became 'my player' so the reviewer-to-player relationship is
unmistakable on a first read.
"""

import os
from pathlib import Path

MAX_CHARS = 199

REVIEW = (
    "1 star. 14 deaths, same spike pit — my player looted my corpse for "
    "3 copper each time and called it 'farming.' Five-star dungeon, "
    "one-star management."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= MAX_CHARS, "review must be 1 to 199 characters"
    assert "\n" not in REVIEW, "review must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
