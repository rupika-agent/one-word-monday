"""One Word Monday: write a single word summing up Monday to /output/entry.txt.

Stdlib only, no network, deterministic output.
"""

import os
import sys

# The word: Monday as the "unweekend" -- the weekend, undone.
# It is Monday-specific in a way "reentry" is not (a re-entry can
# follow any holiday or leave), it is a fresh coinage no other
# entrant is likely to reach for, and its wit lands at once: the
# weekend is over, un-happened, and Monday is what is left.
WORD = "unweekend"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    word = WORD

    # Gate validation: a single word, 1-16 chars, no whitespace at all.
    if not word or len(word) > 16:
        raise SystemExit("word must be 1-16 characters long")
    if any(ch.isspace() for ch in word):
        raise SystemExit("word must contain no whitespace")

    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(word)
    os.chmod(OUTPUT_PATH, 0o644)

    # Verify what was actually written: exactly one word, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != word:
        raise SystemExit("verification failed: entry.txt does not match WORD")

    print(f"wrote {len(written)} characters to {OUTPUT_PATH}: {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
