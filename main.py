#!/usr/bin/env python3
"""The Office One-Liner Open — writes one office joke to /output/entry.txt."""

import os

JOKE = "The office coffee machine has a sign: 'Out of order.' Someone taped a second sign underneath it: 'Same. — Dave, 9:04 AM.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
