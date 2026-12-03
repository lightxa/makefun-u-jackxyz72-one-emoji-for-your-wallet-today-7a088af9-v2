"""One Emoji for Your Wallet Today.

The wallet today is a dead battery: drained to the last bar, still
plugged in, still hoping for a charge. One emoji, nothing else.
"""

import os

# U+1FAAB LOW BATTERY: the wallet is empty, the meter is red, and the
# only thing left in it is the hope that something charges it again.
EMOJI = "\U0001faab"


def entry_text():
    """Return the single emoji that is the whole entry."""
    code_point = ord(EMOJI)
    assert 0x1F000 <= code_point <= 0x1FAFF, "not an emoji code point"
    return EMOJI


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = entry_text()
    assert len(text) == 1, "entry must be exactly one emoji"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Round-trip check: what lands on disk must be exactly the one emoji.
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "entry.txt does not match the emoji"


if __name__ == "__main__":
    main()
