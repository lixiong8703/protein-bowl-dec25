"""Champion line for the make.fun high-protein snack bowl bounty.

R4 revision after independent review: canned beans (dry beans would
break the five-minute promise), shredded cheddar (melts stringy
without a second heating), chips go on top last so they stay crunchy.
"""

LINE = (
    "Microwave 1 cup canned black beans 90 seconds, fork-mash half, "
    "stir 1/2 cup shredded cheddar till stringy, salsa, hot sauce, "
    "top with crushed chips: tangy, crunchy, ~29g protein."
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Return the line if it passes the gate: one line, 1-180 chars."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    for required in ("canned black beans", "fork-mash half",
                     "shredded cheddar till stringy", "top with",
                     "~29g protein"):
        if required not in line:
            raise ValueError(f"entry lost required detail: {required}")
    return line
