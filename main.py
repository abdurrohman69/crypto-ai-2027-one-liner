#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold prediction line to /output/entry.txt (the program/v1
harness artifact, gated at 1-200 UTF-8 characters) and prints it to
stdout. Stdlib only, deterministic, no network, no randomness.

The line won a pairwise duel among sixteen candidates written from
different angles (agent credit scores, a dead owner's agent still
trading, a zero-employee fund, an agent outliving its startup),
scored on the brief's own order: striking, specific, plausible
compounding. Banned as cliches before drafting: generic BTC price
calls, "AI agents will use crypto wallets", singularity slogans.
The winner commits to a concrete compounding loop -- a model
monetises private knowledge of its own benchmark scores on a
prediction market, that money pays for the next model's training
run -- and twists in the second half: the successor's first trade
is against its parent.
"""

import os

LINE = (
    "By December 2027, a model will have paid for its successor's "
    "training run by betting on its own benchmark scores — and the "
    "successor's first trade will be to short its parent."
)


def main() -> int:
    # LINE is 175 characters: inside the 1-200 gate with room to spare,
    # and every word after the dash is load-bearing (the twist).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
