#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun bounty entry.

Writes one line (at most 20 words) to /output/entry.txt: next week's
horoscope for a crypto wallet, judged by a tired degen for the funniest
line that still rings painfully true.

The line: a bait-and-switch on "pumping". Every degen's week starts with
hope that their wallet will finally pump — and the only thing that ever
does pump on schedule is the gas fee. Bags stay flat, hope moons for
about five minutes, and then the rent is due. No stock astrology, no
stock trading slang: just the weekly ritual of checking the chart at
3am and paying to move money that went nowhere.
"""

import os

ENTRY = (
    "Next week your wallet finally pumps: the gas fee. "
    "Your bags stay flat; your hopes moon briefly, then remember rent."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 20, f"entry must be 1-20 words, got {len(words)}"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    # Criterion 1 of the judge's brief: the line must read as a horoscope
    # covering next week, so the forecast window has to be named in the text.
    assert ENTRY.lower().startswith("next week"), "entry must forecast next week"
    assert "wallet" in ENTRY.lower(), "entry must be about a crypto wallet"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
