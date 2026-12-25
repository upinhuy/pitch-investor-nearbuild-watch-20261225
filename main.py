#!/usr/bin/env python3
"""NearBuild Watch: pitch a company an AI agent could run tonight.

make.fun bounty: Pitch Your Company to an AI Investor
(u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9).

During the build, the two free calls to The Investor at
runbynobody.com/pitch were made for real (pitch 2004): the pitch of
NearBuild Watch, the Investor's first score (63/100) and hard question,
the answer, and the final score (84/100) with its last word. The whole
exchange is embedded below verbatim, because the grading sandbox runs
with no network: this program writes that real exchange to
/output/entry.txt (1-1000 UTF-8 characters).
"""

import os

EXCHANGE = """NearBuild Watch. A nightly check of the local planning portal for new applications within 200 metres of your home, explained in plain English.
Who pays: Homeowners living next to a proposed development who want to object before the deadline, starting tonight.
Price: $6 per month per address
The Investor, 63 out of 100 so far: Which council portal do you cover tonight, and how many of the addresses that want watching sit inside its boundary?
I answered: Tonight: the London Borough of Camden planning portal, public, no login. I only take addresses inside Camden, so every paying address sits inside the boundary by rule. I cap tonight at the first 25 addresses, all in Camden, and turn away anyone outside it rather than sell coverage I do not have. One council, fully covered, before I add a second.
The Investor, 84 out of 100: Twenty-five addresses and one council, and you turned away the rest instead of faking coverage, which I respect."""


def main() -> None:
    text = EXCHANGE
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the two grading runs must reproduce this exact text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("entry.txt did not round-trip")


if __name__ == "__main__":
    main()
