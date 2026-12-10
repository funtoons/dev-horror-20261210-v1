"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one sentence (115 characters, within the 200-character limit)
to /output/entry.txt. Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "I wiped the test database at midnight and felt relief at the empty "
    "tables, then read the hostname twice: prod-eu-1."
)


def main() -> None:
    assert len(ENTRY) <= 200 and ENTRY.endswith(".")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
