"""Champion line for the make.fun high-protein snack bowl bounty."""

LINE = (
    "Microwave 1 cup black beans 90 seconds, fork-mash half, stir in "
    "1/2 cup cheddar till stringy, add salsa, lime, hot sauce, crushed "
    "tortilla chips: tangy, crunchy, ~29g protein."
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
    return line
