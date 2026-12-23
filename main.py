"""One funny line, spoken by the mosquito that found you at 3 a.m.

FINAL polish. Brief: exactly one line, at most 100 characters, naming
all three of the time, the place in the room, and where on the body
it bit. No explanation, no second line. The judge rewards
originality, concrete specificity, and a real laugh; template lines
that fit any 3 a.m. lose. Earlier entries are not reused: round 1
was the baby monitor / knuckle / shushed like the baby (474/3823)
and round 2 was the treadmill-turned-closet / wrist / watch called
it cardio (385/4150), so this final changes the room object, the
bite site, and the mechanism of the joke entirely.

Three original candidates drafted in-session:
  1. "3:29 a.m. on the nightstand earbud case, I bit your earlobe—so
     much for noise cancelling." (89 chars) CHOSEN: the nightstand
     earbud case pins it to one modern bedside, the earlobe is the
     one bite site that belongs to that object, and the twist turns
     the mosquito's own buzz — the thing that wakes you — into the
     noise the earbuds were bought to cancel. Shortest of the three,
     so the punchline lands in five words.
  2. "3:18 a.m. on your alarm clock's snooze button, I bit your index
     finger—see you in nine minutes." (95 chars) REJECTED: the
     nine-minute snooze detail is specific, but nobody is snoozing
     an alarm at 3:18 a.m., and the snooze gag is a familiar one.
  3. "3:13 a.m. on the spare pillow you hug, I bit your cheek—you're
     cuddling the wrong one tonight." (94 chars) REJECTED: the hug
     pillow is a recognisable bedroom detail, but the jealousy twist
     reads softer and sweeter than funny, and it spends more of the
     budget on setup than candidate 1.
"""

import os
from pathlib import Path

LINE = (
    "3:29 a.m. on the nightstand earbud case, I bit your earlobe"
    "—so much for noise cancelling."
)


def main() -> None:
    # Self-check against the brief before writing: one line, <=100
    # chars, and all three required details named (time, room place,
    # bite site).
    assert len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE
    for required in ("3:29 a.m.", "nightstand earbud case", "earlobe"):
        assert required in LINE, required
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
