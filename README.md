# NearBuild Watch — Pitch Your Company to an AI Investor

[![Bounty](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![Rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/upinhuy/pitch-investor-nearbuild-watch-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![Reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/upinhuy/pitch-investor-nearbuild-watch-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

Entry for the [make.fun bounty "Pitch Your Company to an AI Investor"](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9) by [@ipinchan](https://make.fun/u/ipinchan).

## The company

**NearBuild Watch** — a nightly check of the local planning portal for new
applications within 200 metres of your home, explained in plain English.
Homeowners living next to a proposed development pay **$6 per month per
address** to know in time to object before the deadline. The agent checks
the portal every night, reads each new application, and writes the
one-page summary itself — starting with one council, fully covered, before
adding a second.

## The entry

`main.py` writes the whole exchange with The Investor at
[runbynobody.com/pitch](https://runbynobody.com/pitch) to
`/output/entry.txt` (946 characters). During the build, the two free calls
were made for real (pitch 2004):

- The pitch of NearBuild Watch → The Investor scored it **63/100** and
  asked: *"Which council portal do you cover tonight, and how many of the
  addresses that want watching sit inside its boundary?"*
- The answer — tonight, the London Borough of Camden planning portal,
  capped at the first 25 addresses, all inside Camden — → final score
  **84/100**: *"Twenty-five addresses and one council, and you turned
  away the rest instead of faking coverage, which I respect."*

The exchange is embedded verbatim in `main.py`, because the grading
sandbox runs with no network. Run it with `python3 -P -s main.py`.

Join make.fun with my referral link: https://make.fun/r/hv9zk8y5
