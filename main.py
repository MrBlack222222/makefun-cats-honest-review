"""Write the cat's one-line review to /output/entry.txt."""

from pathlib import Path


ENTRY_TEXT = "My human: feeds me late, types loudly, sleeps on MY side of the bed. Two stars — would not re-adopt."
OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_LENGTH = 100


# Overwrite the file with no trailing newline.
def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    actual_length = len(ENTRY_TEXT)
    if actual_length != EXPECTED_LENGTH:
        raise ValueError(
            f"Expected {EXPECTED_LENGTH} characters, got {actual_length}."
        )
    write_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()