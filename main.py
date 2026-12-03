"""Choose a real word using the bounty's five criteria, in priority order."""

from pathlib import Path
import sys


# Each score is 0-5: one word, one-breath impact, charge, freshness,
# and ability to stand alone. Notes explain editorial judgments, not output.
CRITERIA = ("one_word", "impact", "charge", "freshness", "stands_alone")
# Revision: eligibility is a hard gate before subjective comparisons.
EXCLUDED = frozenset({
    "petrichor", "serendipity", "love", "hope", "freedom", "eternity"
})
LEXICON = (
    ("Undertow", (5, 5, 5, 5, 5),
     "One unbroken word, three quick syllables, a bodily pull and hidden danger; "
     "an unexpected choice for beauty that makes its own immediate image."),
    ("Afterglow", (5, 5, 5, 4, 5), "Warm light and lingering feeling; a familiar poetic choice."),
    ("Incandescence", (5, 4, 5, 4, 5), "Radiant intensity, with a longer mouthful of syllables."),
    ("Moonstruck", (5, 5, 4, 4, 5), "Lunar wonder and romantic foolishness in one quick beat."),
    ("Thunderstruck", (5, 4, 5, 4, 5), "Shock made audible; its consonants slow the landing."),
    ("Apricity", (5, 4, 4, 4, 2), "Lovely winter warmth, but the meaning needs a gloss."),
    ("Halcyon", (5, 4, 4, 3, 4), "Dreamlike calm, softened by familiar nostalgic use."),
    ("Susurrus", (5, 4, 4, 5, 2), "A whispering sound whose definition is less immediate."),
    ("Mellifluous", (5, 4, 4, 3, 4), "Flows beautifully, though it mostly describes beauty."),
    ("Syzygy", (5, 3, 4, 4, 2), "Striking alignment; pronunciation and meaning slow impact."),
    ("Ineffable", (5, 4, 4, 3, 4), "Suggests wonder while leaving the sensation unnamed."),
    ("Wildfire", (5, 5, 5, 3, 5), "Immediate heat and danger, but a more expected power word."),
)


def choose_word():
    """Compare scores lexicographically to preserve the judge's priorities."""
    for word, scores, note in LEXICON:
        assert word.isascii() and word.isalpha() and len(word.split()) == 1
        assert 1 <= len(word) <= 280 and word.casefold() not in EXCLUDED
        assert len(scores) == len(CRITERIA)
        assert all(isinstance(score, int) and 0 <= score <= 5 for score in scores)
        assert note
    # Alphabetical tie-breaking keeps equal editorial scores deterministic.
    return min(LEXICON, key=lambda candidate: (
        tuple(-score for score in candidate[1]), candidate[0]
    ))[0]


def main():
    word = choose_word()
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(word.encode("utf-8"))
    sys.stdout.write(word)


if __name__ == "__main__":
    main()
