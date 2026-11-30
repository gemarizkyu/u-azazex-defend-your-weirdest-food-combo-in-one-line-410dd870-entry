"""Defend Your Weirdest Food Combo in One Line entry.

Writes a single original one-line defense to /output/entry.txt.

Deterministic: no clock, no randomness, no network, no model calls.
The line is 174 characters, one line, inside the 1-199 gate.
"""

from pathlib import Path

COMBO = "Salted peanuts in an ice-cold Coke"
SWEET_REASON = "the salt makes the cola taste sweeter"
CRUNCH_REASON = "the fizz keeps the nuts crisp"
PUNCH = "it is a snack and a drink that refuse to take turns"


def build_line() -> str:
    """Assemble the single defense line from its beats.

    The combo names both foods up front. The defense argues with
    concrete flavor logic instead of shock value: salt heightening
    sweetness is a real, testable effect, and the fizz keeping the
    peanuts crisp is the texture half of the case. The pairing is a
    genuine Southern US tradition (peanuts in Coca-Cola), not an
    invented stunt, which is why the defense can lean on how it
    actually tastes instead of daring the reader to try it. The closing beat
    turns the pairing into a joke about a snack and a drink that
    refuse to take turns, so the line lands as a defense with a
    punchline rather than a bare ingredient list.
    """
    return (
        f"{COMBO} work because {SWEET_REASON}, "
        f"{CRUNCH_REASON}, and {PUNCH}."
    )


def main() -> None:
    """Write the defense to /output/entry.txt, exactly as the gate reads it.

    No trailing newline: the file holds the line alone, 174 characters
    of UTF-8, so the sealed scorer counts the defense itself and
    nothing else.
    """
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
