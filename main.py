#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule -- one sentence, under 200 characters --
to /output/entry.txt. Pure standard library, deterministic: the same
line is written on every run.
"""

import os

# The rule: it names a specific trap (a failure that reports success)
# and hands over a concrete move (assert the actual result, not the
# exit code), in one sentence short enough to recall mid-debug.
RULE = (
    "When the output is wrong but everything reports success, "
    "stop trusting the green checks and assert the actual result "
    "\u2014 the bug is hiding behind the success signal."
)


def main() -> None:
    assert 1 <= len(RULE) <= 199, "rule must be 1-199 characters"
    assert RULE.strip(), "rule must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the one sentence.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
