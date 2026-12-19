"""One-liner entry: a driveway standoff escalates from rent to a tip."""

import os

ENTRY = "Sorry I'm late — a goose claimed my driveway, charged bread as rent, then chased me for a tip."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
