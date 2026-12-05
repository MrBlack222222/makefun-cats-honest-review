from pathlib import Path


ENTRY_TEXT = "My human: feeds me late, types loudly, sleeps on MY side of the bed. Two stars — would not re-adopt."
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()