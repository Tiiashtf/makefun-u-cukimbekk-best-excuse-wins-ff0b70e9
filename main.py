#!/usr/bin/env python3
"""Best Excuse Wins: choose one deadline excuse by the published judge brief.

The brief, in order, rewards: staying on the missed-deadline subject, a
sayable voice with specific detail, surprise or understatement over stock
phrases, landing on first reading, and tightness.  Each candidate below is
stored as the two beats a spoken excuse actually has -- the plausible setup
a colleague expects, and the turn that reframes it -- and the program scores
the assembled sentence against those five criteria before writing the winner
to /output/entry.txt.
"""

from pathlib import Path
import re

# (setup, turn) pairs.  The setup must sound like an ordinary work mishap;
# the turn is where the laugh is supposed to arrive, so it sits late.
CANDIDATES = [
    ("Sorry, I missed the deadline perfecting the file name,",
     "then realized the file still just said 'final version coming soon.'"),
    ("Sorry, I missed the deadline watching the upload bar hit 99%,",
     "where it apparently decided to retire."),
    ("I treated 'due Friday' as a personality trait rather than a date,",
     "right up until Friday disagreed."),
    ("Sorry, my calendar reminder popped up and I clicked snooze,",
     "which my past self had apparently been doing since Tuesday."),
    ("I opened the document to make one tiny fix",
     "and surfaced forty minutes later inside an article about otters."),
    ("Sorry, I set three alarms for the deadline",
     "and then lost a negotiation with all three of them."),
    ("Sorry, I missed the deadline because the file is named final_FINAL_v9",
     "and I'm now too afraid to open it."),
    ("Sorry, my laptop updated and restarted,",
     "then came back with the confidence of a stranger who had never met my files."),
    ("I kept rewriting the first sentence,",
     "and the rest of the work waited politely behind it like a queue."),
    ("Sorry, I checked one small fact before sending it",
     "and emerged an hour later with seventeen tabs and no document."),
    ("I missed it because the deadline and I had a staring contest;",
     "I blinked first, and it left without saying goodbye."),
    ("Sorry, the work is done, but I renamed the file so carefully",
     "that now even I would need a search party to find it."),
]

# Phrases a comedy editor has read a thousand times; presence costs points.
STOCK = ("dog ate", "traffic was", "internet was down", "alarm didn't",
         "lost track of time", "something came up", "my computer crashed")

# Concrete, pictureable details earn the "specific voice" criterion.
CONCRETE = ("file", "upload", "99%", "friday", "snooze", "tuesday", "otters",
            "alarms", "final_final_v9", "laptop", "tabs", "queue", "search party")

DEADLINE_WORDS = ("deadline", "due", "missed", "late", "sending", "finished",
                  "file", "document", "work")


def assemble(setup: str, turn: str) -> str:
    return f"{setup} {turn}"


def score(sentence: str) -> float:
    low = sentence.lower()
    words = re.findall(r"[a-z0-9%']+", low)
    points = 0.0

    # 1. On subject: an excuse a colleague would tie to the missed deadline.
    points += 3.0 * sum(w in low for w in DEADLINE_WORDS)
    if "sorry" in low or "missed" in low:
        points += 4.0

    # 2. Specific, sayable detail rather than a generic shrug.
    points += 2.5 * sum(c in low for c in CONCRETE)
    if re.search(r"\d", sentence):          # a number pins the scene down
        points += 3.0
    if "'" in sentence:                      # quoted words give it a voice
        points += 2.0

    # 2b. Voice: an excuse where the speaker is plainly the culprit is
    #     funnier, and more sayable, than one blaming a machine.
    for owned in ("i spent", "i kept", "i treated", "i renamed", "i checked",
                  "i named", "i set", "i opened"):
        if owned in low:
            points += 3.0
    for blamed in ("upload bar", "laptop updated", "reminder popped"):
        if blamed in low:
            points -= 3.0

    # 3. Surprise: a late turn marker, and no stock phrasing.
    for marker in ("then", "apparently", "right up until", "still just",
                   "too afraid", "never met"):
        if marker in low:
            points += 2.0
    points -= 6.0 * sum(s in low for s in STOCK)

    # 4. Lands first time: short average words, no clause pile-up.
    avg = sum(len(w) for w in words) / max(len(words), 1)
    points += max(0.0, 8.0 - avg)
    points -= 1.5 * sentence.count(",")

    # 5. Tightness: full marks inside 90-135 chars, fading outside it,
    #    and the gate's 140-character cap is a hard wall.
    n = len(sentence)
    if n > 140:
        return float("-inf")
    points += 10.0 if 90 <= n <= 135 else max(0.0, 10.0 - abs(n - 112) / 6.0)
    return points


def main() -> None:
    ranked = sorted(
        ((score(s), s) for s in (assemble(a, b) for a, b in CANDIDATES)),
        reverse=True,
    )
    best = ranked[0][1]
    assert 1 <= len(best) <= 140 and best.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(best + "\n", encoding="utf-8")
    for points, sentence in ranked:
        print(f"{points:6.2f}  {len(sentence):3d}  {sentence}")


if __name__ == "__main__":
    main()
