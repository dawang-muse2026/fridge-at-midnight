"""One Line: The Fridge at Midnight entry.

Print one original one-sentence joke about opening the fridge at
midnight, and write it to /output/entry.txt.

Standard library only. Deterministic: the same single line on every run.
"""

import os

# The entry: one original one-liner.
# The joke turns the fridge light into a witness: the midnight snack
# becomes a hostage negotiation, and the hostage is a single pickle.
# Competition gate: 1-280 UTF-8 characters, exactly one sentence, one line.
# Length is enforced in main() before anything is written, so a bad
# edit to this constant can never silently produce an invalid entry.
JOKE = "I opened the fridge at midnight and the light came on like it had caught me mid-crime, standing there in the dark, negotiating with a single pickle over who gets to leave first."

# Competition entry limits (characters, not bytes).
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 280


def validate_entry(text: str) -> None:
    """Fail fast if the entry violates the competition's length gate."""
    length = len(text)
    if not MIN_ENTRY_LEN <= length <= MAX_ENTRY_LEN:
        raise SystemExit(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, got {length}"
        )


def main() -> None:
    validate_entry(JOKE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
