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
    return True


def emit(text, out_path="/output/entry.txt"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


def confirm(out_path="/output/entry.txt"):
    """Read the written file back and re-check it against the gate."""
    with open(out_path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "round-trip mismatch"
    assert gate(back), "gate failed on read-back"
    return back


def main():
    assert gate(ENTRY), "gate failed: entry does not satisfy the rules"
    emit(ENTRY)
    back = confirm()
    print("OK: wrote %d chars to /output/entry.txt" % len(back))
    print(back)


if __name__ == "__main__":
    main()
