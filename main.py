"""The Robots Moved In: One-Line Joke Contest — make.fun entry for
u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os
import re

LINE = "My vacuum has opinions now, my kettle gives life advice, and the toaster just unionised — the robots didn't invade, they moved in and started redecorating."

# The brief sets no hard cap; keep it to one tight breath of a joke.
MAX_CHARS = 200


def validate(text):
    """A one-line joke is one clean sentence: no stray whitespace,
    no double spaces, exactly one sentence terminator."""
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert "  " not in text, "entry has a double space"
    assert len(re.findall(r"[.!?]", text)) == 1, "entry must be exactly one sentence"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    validate(LINE)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
