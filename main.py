"""One-line entry for make.fun competition u-mfnakmal-best-one-line-of-python-04eb5875.

Writes a single original line of text to /output/entry.txt.
Stdlib only. No network, no secrets, no external calls.
"""

import os

ENTRY = 'import sys,collections; [print(f\'{w:>12} {"#"*n}\') for w,n in collections.Counter(sys.stdin.read().lower().split()).most_common(10)]'

MAX_CHARS = 500


def gate(text):
    """Return True iff text satisfies the competition gate."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) != len(text.strip()):
        return False
    if "\n" in text or "\r" in text:
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    # Reject control characters (incl. tabs) — entry must be plain text.
    if any(ord(ch) < 32 for ch in text):
        return False
    # Reject runs of 2+ consecutive whitespace chars inside the line:
    # a real one-liner has single spaces only; padded/whitespace-only
    # segments must not slip through.
    if "  " in text:
        return False
    # Explicit UTF-8 byte-length check: the file is read back as UTF-8,
    # so the encoded size must stay within the char budget's byte bound.
    if len(text.encode("utf-8")) > MAX_CHARS * 4:
        return False
    return True


def emit(text, out_path="/output/entry.txt"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


def confirm(out_path="/output/entry.txt"):
    """Read the written file back and re-check it against the gate."""
    if not os.path.exists(out_path):
        raise FileNotFoundError(
            "confirm failed: %s was not created by emit()" % out_path
        )
    with open(out_path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY:
        raise AssertionError(
            "round-trip mismatch: read back %d chars, expected %d chars"
            % (len(back), len(ENTRY))
        )
    if not gate(back):
        raise AssertionError(
            "gate failed on read-back: %d chars, %d UTF-8 bytes"
            % (len(back), len(back.encode("utf-8")))
        )
    return back


def main():
    assert gate(ENTRY), "gate failed: entry does not satisfy the rules"
    emit(ENTRY)
    back = confirm()
    print("OK: wrote %d chars to /output/entry.txt" % len(back))
    print(back)


if __name__ == "__main__":
    main()
