"""One Emoji for the Market Today — make.fun bounty entry.

Market read for Saturday 2026-12-05 (checked before writing this entry):
  * Bitcoin crashed from ~$59,642 on Dec 3 to a low of ~$41,541 on Dec 5,
    a ~30% drawdown in about 45 hours; -15% to -19% in the last 24h alone.
  * $3.6-3.7B of leveraged positions liquidated in 24h; open interest -18%.
  * Crypto Fear & Greed Index at 8-9: extreme fear.
  * Nasdaq fell 2.4% on Friday (Nvidia -7.8%, chips -6.4%); gold and
    Treasuries rallied while Bitcoin kept sliding — the "hedge" failed.

The market is not just down, it is melting: positions, leverage, and the
digital-gold narrative all liquefying at once. One emoji captures that:

    🫠  U+1FAE0 MELTING FACE

A face losing its shape — funny, sharp, and exactly what a -30% weekend
melt feels like. No words, no charts, just the melt.

This program is deterministic: it writes that one emoji, and nothing else,
to the entry file. No network, no randomness, no clock.
"""

import os
from pathlib import Path

# The entry: exactly one emoji, U+1FAE0 MELTING FACE.
ENTRY = "\U0001fae0"

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # Gate: the bounty allows one emoji only, no words. Refuse to write
    # anything that is not exactly one code point, so a bad edit can never
    # silently produce an invalid entry.
    if len(ENTRY) != 1 or ENTRY.isspace() or ENTRY.isalnum():
        raise ValueError("entry must be exactly one emoji, got %r" % ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
