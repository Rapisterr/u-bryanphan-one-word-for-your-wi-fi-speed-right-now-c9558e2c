"""One word for my Wi-Fi speed right now, plus a brief punchy note.

Writes the entry text to /output/entry.txt (the bounty gate), falling
back to ./output/entry.txt when /output is not writable locally.
"""

import os

ENTRY = "Trickled. Dad's video call freezes on his own eyebrow."


def check(entry: str) -> None:
    """Enforce the bounty caps: one word, note <= 8 words / 100 chars,
    whole text <= 180 chars."""
    word, _, note = entry.partition(". ")
    assert word and " " not in word, "first token must be a single word"
    assert len(note.split()) <= 8, "note over eight words"
    assert len(note) <= 100, "note over 100 characters"
    assert 1 <= len(entry) <= 180, "entry outside the 1-180 gate"


def main() -> None:
    check(ENTRY)
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            print(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
