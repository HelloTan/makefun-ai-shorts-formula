#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one compact, repeatable formula for AI Shorts to /output/entry.txt.

The formula locks three things: the hook (first 2 seconds), the caption
system (word-by-word, what gets highlighted and why), and the retention
structure (a second-by-second beat map with re-hooks and a payoff ending).
It names the exact tool chain and settings, applies the formula beat by
beat to the example Short "I Let My AI Farm a Testnet While I Slept",
and ends with how the three locks carry from one Short to the next in a
series. Output is deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "HOOK 2s: alarm 06:00+'My AI earned while I slept-how much?' "
    "CAPTIONS: word-by-word, bold white, yellow keywords, bottom. "
    "BEATS: 02:00/03:30/05:00, 1 line each; one failure; balance; next question. "
    "TOOLS: GPT-4o, 11Labs, CapCut, 1080x1920/30fps. "
    "SERIES: same hook+captions+end Q."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
