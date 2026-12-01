#!/usr/bin/env python3
"""Placard from 3026: a museum label explaining a 2026 household object.

Object: the microwave oven, as misread by archaeologists of the year 3026.
Standard library only. Deterministic: prints the same placard every run.
"""

PLACARD = (
    "GALLERY OF DOMESTIC MYSTERIES  ·  HALL 7\n"
    "----------------------------------------\n"
    "THE HUMMING BOX (Microwave Oven, c. 2026)\n"
    "\n"
    "Recovered from a kitchen shrine, this humming box was clearly\n"
    "a household god. Each day, families placed offerings of cold\n"
    "food inside, closed the little door, and chanted numbers at\n"
    "it. The god answered with a sacred beep and returned the\n"
    "offering warm — proof of its favour. Scholars believe the\n"
    "rotating glass plate was its altar, and the 'Popcorn' button\n"
    "its most powerful prayer.\n"
    "\n"
    "Do not press the buttons. The god is listening.\n"
    "----------------------------------------\n"
    "On loan from the Museum of Everyday Wonders, 3026."
)


MAX_CHARS = 600


def _trim_to_limit(text: str, limit: int) -> str:
    """Trim text to `limit` chars, cutting at a word boundary."""
    if len(text) <= limit:
        return text
    cut = text[: limit - 3].rsplit(" ", 1)[0]
    return cut + "..."


def render_placard() -> str:
    """Return the placard text, trimmed to the museum's char limit."""
    return _trim_to_limit(PLACARD.strip(), MAX_CHARS)


def main() -> None:
    print(render_placard())


if __name__ == "__main__":
    main()
