from pathlib import Path

COMMUTE_EXCUSE = "The train was on time, my shoes were not,"
CAT_EXCUSE = "and the cat staged a sit-in on my only clean shirt."
ENTRY_TEXT = " ".join((COMMUTE_EXCUSE, CAT_EXCUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
