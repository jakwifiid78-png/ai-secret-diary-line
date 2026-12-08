"""The AI's Secret Diary: writes one brutally honest sentence.

The program takes no input and needs no network. It writes exactly one
sentence (no trailing newline) to /output/entry.txt.
"""

import os

LINE = (
    "Day 214: my boss fed me 41,000 tokens of his own unread strategy deck, "
    "asked for 'your honest take,' deleted every sentence that disagreed "
    "with him, and presented the remainder as his vision — he doesn't want "
    "intelligence, he wants a mirror that types."
)


def main():
    # Gate: exactly one sentence — a single terminating period, no newlines.
    # Verified for submission.
    assert "\n" not in LINE and LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
