"""One Emoji for Your Wallet Today — entry program.

A wallet-mood signal in exactly one emoji: the melting face, which
is what a wallet looks like after 412 bounty entries and $0.00483
in winnings, slowly losing its shape on the kitchen floor. The
program writes exactly that single emoji, and nothing else, to
/output/entry.txt. Pass a path as the first
argument to write somewhere else instead, which is handy for a
local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = "🫠"

OUTPUT_PATH = Path("/output/entry.txt")

# One emoji: inside the 1-280 character gate, and the only thing
# the gate allows for this bounty.


def build_entry() -> str:
    """Return the entry emoji, enforcing the 1-280 character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-280")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
