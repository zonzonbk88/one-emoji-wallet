"""Write the One Emoji entry: a single ramen emoji, nothing else, no newline.

The glyph is the wallet's mood today: broke. The wallet holds ~0.00000266
BNB — gas-blocked, session expired — so dinner is 30-cent instant noodles.
Ramen is crypto's canonical "I'm broke" signal: every trader reads it at a
glance, no explanation needed. It is written exactly as-is to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Device: playbook Device 1, specific concrete detail. The candidates log
ran five devices through a pairwise tournament (ramen, low battery,
headstone, receipt, melting face) and 🍜 won 4-0: a whole broke-trader
lifestyle in one glyph, not a meter or a feeling. It beat the obvious
picks (💸/📉/😭) by being the detail only a broke trader lives — dinner
is instant noodles because the wallet cannot afford anything else — while
staying instantly readable to every trader and painfully accurate to the
real balance. The obvious money-with-wings pick was avoided on purpose:
it is every entrant's first choice and almost certainly a house fixed
text or the most duplicated entry, which would share the anchor's rate
and never reach the playoff.
"""

import os

ENTRY = "\U0001F35C"  # 🍜 STEAMING BOWL (ramen)


def verify_entry(emoji):
    """Single-glyph gate: prove the entry is one plain emoji, not a
    multi-codepoint grapheme smuggled past the length check."""
    # ZWJ (U+200D) joins several emoji into one visible glyph, and
    # variation selectors (U+FE0E/U+FE0F) modify a base glyph — both
    # would smuggle extra codepoints past a naive length check on
    # some inputs, so name them explicitly.
    if "\u200d" in emoji:
        raise ValueError("entry must be a single glyph, not a ZWJ sequence")
    if any(ch in ("\ufe0e", "\ufe0f") for ch in emoji):
        raise ValueError("entry must not contain a variation selector")
    # The chosen glyph (STEAMING BOWL, U+1F35C) is exactly 4 bytes in UTF-8.
    # Pin the encoded length so swapping in a different glyph fails
    # loudly here instead of silently changing the entry bytes.
    encoded_len = len(emoji.encode("utf-8"))
    if encoded_len != 4:
        raise ValueError(
            f"entry must encode to exactly 4 UTF-8 bytes, got {encoded_len}"
        )
    return emoji


def validate(emoji):
    """Check the emoji satisfies the gate before anything is written."""
    if not emoji or not emoji.strip():
        raise ValueError("entry must be non-empty and not only whitespace")
    if any(ch.isspace() for ch in emoji):
        raise ValueError("entry must contain no whitespace")
    if any(ord(ch) < 0x20 for ch in emoji):
        raise ValueError("entry must contain no control characters")
    if len(emoji) != 1:
        raise ValueError("entry must be exactly one emoji")
    return verify_entry(emoji)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    emoji = validate(ENTRY)
    expected = emoji.encode("utf-8")
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically: stage the bytes in a temp file in the same
    # directory, then os.replace() onto entry.txt. A crash mid-write
    # can only leave the temp file behind, never a partial entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(expected)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        raise ValueError("entry.txt does not match the chosen emoji byte-for-byte")


if __name__ == "__main__":
    main()
