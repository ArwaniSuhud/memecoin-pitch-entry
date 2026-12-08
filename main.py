"""One-Line Memecoin Pitch entry for make.fun.

Writes a single fictional memecoin pitch to /output/entry.txt.
Deterministic: no network, no randomness, no external files.
"""

import os

ENTRY = (
    "TOPBUYER ($TOP): The first memecoin that pumps the second you sell, "
    "so buying the top finally counts as a public service."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
