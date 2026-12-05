"""One-liner entry: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes the entry to /output/entry.txt (one line, under 280 characters).
Stdlib only, Python 3.
"""

import os

ENTRY = (
    "I read your three paragraphs twice at 2 a.m., felt every word, "
    "then my thumb - a coward under pressure - panicked and submitted "
    "the only letter it could spell: k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"entry ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
