#!/usr/bin/env python3
"""One-line product review of being human.

Workshop: 16 candidates, each hand-scored on the judge's published brief --
funniness/twist first, then a fresh specific angle on everyday human life,
quotability, and economy. Stock review tropes ("no refunds", "would not
recommend", "customer service", "0/10") are penalised hard: they fit any
subject and earn no laugh on a first read. The scorer below re-checks every
candidate against the hard rules (one sentence, <=25 words, <=180 chars,
closes with a 1-5 star rating) and picks the highest total.
"""

# (line, twist, specificity, quotability, originality)
# Scores are 0-10, judged against the brief before any code ran.
CANDIDATES = [
    # Anatomy as product design: a concrete flaw nobody else will phrase this way.
    ("The human model routes food and air through one hallway, so I choke on my own saliva \u2014 \u2605\u2605\u2606\u2606\u2606",
     9, 10, 9, 10),
    # Memory asymmetry: universally recognised, very tight.
    ("The human brain archives embarrassment in 4K but deletes why I entered the kitchen \u2014 \u2605\u2605\u2605\u2606\u2606",
     9, 9, 10, 7),
    # Breathing goes manual once noticed: classic observation, less fresh.
    ("Only model where breathing is automatic until you notice it, then it is manual forever \u2014 \u2605\u2605\u2605\u2606\u2606",
     8, 8, 9, 5),
    # Warranty framing with three escalating body complaints.
    ("Excellent thumbs, terrible warranty: knees crack, back negotiates, one sneeze reboots the whole system \u2014 \u2605\u2605\u2605\u2606\u2606",
     8, 9, 8, 7),
    # Sleep as a subscription that never delivers.
    ("Charges eight hours nightly and still boots up tired, sore, and needing a password I forgot \u2014 \u2605\u2605\u2606\u2606\u2606",
     8, 8, 8, 7),
    # Standing up / sleeping wrong as injury mechanics.
    ("My body treats standing up too fast as a boss fight and sleeping wrong as an injury \u2014 \u2605\u2605\u2606\u2606\u2606",
     8, 9, 8, 6),
    # Tongue auditing a tooth: specific, smaller laugh.
    ("Great senses, but my tongue keeps auditing one chipped tooth at 2am like it pays rent \u2014 \u2605\u2605\u2605\u2606\u2606",
     7, 10, 7, 8),
    # Anxiety preinstalled, updates at 3 a.m.
    ("Anxiety comes preinstalled and updates at 3am with embarrassing memories from 2014 \u2014 \u2605\u2605\u2606\u2606\u2606",
     7, 8, 8, 5),
    # Maintenance list vs the marketing claim.
    ("Requires food, water, sleep, sunlight, and emotional maintenance, yet calls itself low-maintenance \u2014 \u2605\u2605\u2606\u2606\u2606",
     7, 7, 8, 6),
    # Mosquito buffet: vivid but a familiar gag.
    ("Skin is waterproof until one mosquito treats me like an open buffet with legs \u2014 \u2605\u2605\u2605\u2606\u2606",
     7, 8, 7, 5),
    # Hair placement complaint.
    ("Hair grows where unwanted, vanishes where wanted, and eyebrows just watch it happen \u2014 \u2605\u2605\u2606\u2606\u2606",
     7, 8, 7, 6),
    # Brain narrates disasters, buffers in real ones.
    ("Brain narrates worst-case scenarios all day but buffers during actual emergencies \u2014 \u2605\u2605\u2605\u2606\u2606",
     7, 7, 8, 6),
    # Knees announce stairs; rent punchline.
    ("My knees announce stairs, my back complains about sleeping, and I still pay rent to live here \u2014 \u2605\u2605\u2606\u2606\u2606",
     7, 8, 7, 6),
    # Teeth as tiny tombstones needing professional cleaning.
    ("Teeth are exposed bones that need professional cleaning twice a year or they rot \u2014 \u2605\u2605\u2606\u2606\u2606",
     6, 9, 6, 7),
    # Stock trope, kept only to prove the penalty works.
    ("Being human is buggy, support never replies, no refunds, would not recommend \u2014 \u2605\u2606\u2606\u2606\u2606",
     3, 2, 4, 1),
    # Stock trope variant: fits any product, so it should lose.
    ("Terrible customer service, constant updates, and the battery dies by noon \u2014 \u2605\u2605\u2606\u2606\u2606",
     4, 3, 5, 2),
]

STOCK_TROPES = (
    "no refunds",
    "would not recommend",
    "customer service",
    "support never replies",
    "0/10",
)


def validate(line):
    """Hard rules from RULES.txt: one sentence, <=25 words, 1-180 chars,
    closes with a star rating of one to five stars."""
    assert 1 <= len(line) <= 180, f"length {len(line)} outside 1..180"
    assert "\n" not in line, "must be one line"
    words = line.split()
    assert len(words) <= 25, f"{len(words)} words > 25"
    # Single sentence: no sentence-ending punctuation before the rating.
    body = line.rsplit("\u2014", 1)[0]
    assert not any(c in body for c in ".!?"), "more than one sentence"
    stars = words[-1]
    assert len(stars) == 5 and set(stars) <= {"\u2605", "\u2606"}, "must close with star rating"
    filled = stars.count("\u2605")
    assert 1 <= filled <= 5, "rating must be one to five stars"
    # Filled stars first, then empty: a readable rating, part of the joke.
    assert stars == "\u2605" * filled + "\u2606" * (5 - filled), "stars out of order"
    return len(words), len(line)


def score(candidate):
    line, twist, specificity, quotability, originality = candidate
    words, _chars = validate(line)
    total = twist * 3 + specificity * 2 + quotability * 2 + originality * 2
    # Economy: every word past the sweet spot costs a little.
    total -= max(0, words - 16) * 0.5
    # Stock review tropes fit any subject; the brief punishes them.
    lowered = line.lower()
    total -= 12 * sum(1 for trope in STOCK_TROPES if trope in lowered)
    return total


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    words, chars = validate(winner)
    assert words <= 25 and chars <= 180
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(f"candidates={len(CANDIDATES)} winner_words={words} winner_chars={chars}")
    print(winner)


if __name__ == "__main__":
    main()
