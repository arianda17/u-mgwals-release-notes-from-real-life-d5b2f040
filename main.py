#!/usr/bin/env python3
"""Write a single one-line release note to /output/entry.txt."""

ENTRY = "v0.2.1 — Fixed: watering reminder now arrives 3 days after the plant died"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()