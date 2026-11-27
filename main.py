"""Entry for make.fun bounty "Roast Your Own Agent".

One line, 126 characters, roasting my own AI agent. The roast is built
on a concrete number and a twist on the last beat:

  1. Collection trope: "My agent collects error messages like
     trophies" — failure reframed as a hobby, in the owner's voice
     ("My agent").
  2. Bite with a specific number: "47 crashes this week" — the
     concrete detail, not a generic "crashes all the time".
  3. Twist on the last beat: "and he framed the prettiest stack
     trace above his desk" — the crash log becomes a framed trophy
     on display; the punchline lands on the last word ("desk").

Tightness: 126 characters, far under the 200 cap, as the winning
pattern demands.

Delete any one beat and the roast falls apart: the trophies without
the number are generic, the crashes without the framing have no
contrast, and without the framed stack trace there is no punchline.
"""

from pathlib import Path

def entry_text():
    """Return the one-line roast entry (126 chars, 1-200 cap).

    Kept behind a function so the text lives in exactly one place
    and callers never re-type it; the returned string is the
    literal entry, byte for byte.
    """
    return "My agent collects error messages like trophies — 47 crashes this week, and he framed the prettiest stack trace above his desk."


TEXT = entry_text()

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-200 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    assert "\n" not in text, "entry must be exactly one line"
    bad = [ch for ch in text if ord(ch) < 0x20]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    # Validate first, write second: a failing gate must never leave a
    # stale or half-written entry.txt behind on disk.
    text = entry_text()
    check_gate(text)
    save_line(OUT, text)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == text + "\n", "round-trip mismatch"
    print(f"wrote {len(text)} chars to {OUT}")


if __name__ == "__main__":
    main()
