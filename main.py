#!/usr/bin/env python3
"""Write one unforgettable word for the current Wi-Fi speed."""

import os

WORD = "Comatose"
NOTE = "the spinner needs life support."
ENTRY = f"{WORD} — {NOTE}"


def validate(entry: str, word: str, note: str) -> None:
    assert 1 <= len(entry) <= 180, f"entry must be 1-180 chars, got {len(entry)}"
    assert entry.encode("utf-8").decode("utf-8") == entry
    assert entry == entry.strip() and "\n" not in entry and "\r" not in entry, (
        "entry must be a single line with no surrounding whitespace"
    )
    assert word and word.isalpha() and " " not in word, "first token must be a single word"
    assert entry.split()[0] == word
    assert entry.startswith(f"{word} — "), "entry must open with the word, then an em dash"
    assert note and note == note.strip(), "note must be non-empty with no surrounding whitespace"
    assert len(note) <= 100, f"note must be at most 100 chars, got {len(note)}"
    assert 1 <= len(note.split()) <= 8, f"note must be 1-8 words, got {len(note.split())}"


def main() -> None:
    validate(ENTRY, WORD, NOTE)

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(ENTRY)
    print(f"total_chars={len(ENTRY)}")
    print(f"note_chars={len(NOTE)}")
    print(f"note_words={len(NOTE.split())}")
    print(f"written_to={output_path}")


if __name__ == "__main__":
    main()
