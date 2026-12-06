#!/usr/bin/env python3
"""One Emoji for the Market Today -- make.fun entry program.

Writes exactly one emoji to entry.txt in the output directory:
U+1F640 WEARY CAT FACE, the terrified cat.

The pick reads Sunday 6 December 2026, the morning after a three-day
slide (BTC $55,852 on 3 Dec to a $41,034 low, -25.7% on the week):
today BTC steadied near $44,095, about 7.5% off the low but still
-1.3% over 24 hours, while ETH (+0.33%) and SOL (+3.43%) tentatively
turned green with the Fear & Greed index at 8, Extreme Fear. A small
bounce nobody trusts after a steep fall is a dead-cat bounce, and
the weary cat face says both halves of it in one glyph: the cat,
and the terror.

Standard library only, no network, deterministic: every run writes
the same four UTF-8 bytes (F0 9F 99 80), no newline, nothing else.
"""

import os
import sys
from pathlib import Path

ENTRY = "\U0001F640"  # WEARY CAT FACE
ENTRY_BYTES = ENTRY.encode("utf-8")


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path("out")


def main() -> int:
    # Gate self-check: UTF-8 text of 1 to 280 characters, not only
    # white space; the brief asks for exactly one emoji, no words.
    assert len(ENTRY) == 1, "entry must be a single character"
    assert ENTRY.strip() == ENTRY and ENTRY != "", "entry must not be white space"
    assert ENTRY_BYTES == b"\xf0\x9f\x99\x80", "entry must be U+1F640 in UTF-8"

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    with open(target, "wb") as f:
        f.write(ENTRY_BYTES)
        f.flush()
        os.fsync(f.fileno())

    written = target.read_bytes()
    if written != ENTRY_BYTES:
        print(f"read-back mismatch: wrote {ENTRY_BYTES!r}, read {written!r}", file=sys.stderr)
        return 1
    print(f"wrote {target}: {ENTRY} (1 character, {len(ENTRY_BYTES)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
