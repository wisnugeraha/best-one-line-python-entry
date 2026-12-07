# Best One Line of Python — make.fun entry

One-line entry for the make.fun competition
[u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875).

A single line of Python (132 characters, within the 500-character gate)
that reads text from stdin and prints a top-10 word-frequency histogram
with `#` bars — a real log-analysis job in one line. It runs as written:

```sh
echo "hello world hello" | python3 -c "$(cat /output/entry.txt)"
```

Run `python3 main.py`; it writes the line to `/output/entry.txt` and reads
it back to verify the gate (single line, 1–500 chars, non-whitespace).

License: MIT.
