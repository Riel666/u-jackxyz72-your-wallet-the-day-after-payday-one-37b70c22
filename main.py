#!/usr/bin/env python3
"""Write one entry for "Your Wallet the Day After Payday: One Honest Line" to /output/entry.txt.

The entry is "Leather Holding a Receipt": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "Yesterday I was fat. Rent bit $900, a $41 Steam sale nibbled, your cousin's wedding envelope swallowed the rest — now I'm leather holding one receipt and a grudge."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
