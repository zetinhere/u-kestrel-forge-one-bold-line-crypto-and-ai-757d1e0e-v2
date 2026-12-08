#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 (v2).

The program's whole job is to write one line: a bold, specific,
checkable prediction about how crypto and AI compound over 2027.
The line is the entry; everything is judged on it alone.

V2 takes a genuinely different angle from v1 (which bet on agent
micropayments out-transacting humans on Base): the AI agent as an
EMPLOYEE — the first agent on a Fortune 500 payroll.
"""

import os
import sys

# The prediction. Grounded, late 2026:
# - Stablecoin payroll is already real: platforms such as Deel, Remote
#   and Rise pay contractors in USDC today, and USDC payroll volumes
#   grew through 2026 as treasuries and payroll providers adopted it.
# - Agent wallets are production: Coinbase's x402 protocol went from
#   ~59k transactions in Q3 2025 to 138.5M by Q3 2026 (Chainalysis),
#   98.6% settled in USDC — agents already hold and spend money.
# - The leap is narrow and checkable: one named Fortune 500 employer,
#   one agent, a weekly USDC salary, and a W-2 — the moment an agent
#   stops being a tool expense and becomes a line on payroll.
PREDICTION = (
    "In 2027, the first AI agent joins a Fortune 500 payroll \u2014 "
    "a weekly USDC salary and its own W-2."
)


def main() -> int:
    line = PREDICTION.strip()
    if not line or len(line) > 200 or "\n" in line:
        print("prediction fails the gate: must be 1-200 chars, one line",
              file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
