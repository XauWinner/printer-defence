"""The Printer's Defence entry.

Writes the office printer's own one-line excuse, in the first person,
to /output/entry.txt (or $OUTPUT_PATH when set, for local runs).
Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os

ENTRY = (
    "I blinked orange for three weeks; you put a sticky note over my "
    "light saying 'ignore it.' At page 9, five minutes before your "
    "deadline, I did."
)


def validate(text):
    assert 1 <= len(text) <= 200, (
        f"entry must be 1-200 characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must have no surrounding whitespace"
    return text


def main():
    text = validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
