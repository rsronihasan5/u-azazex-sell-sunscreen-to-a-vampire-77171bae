#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (<=199 chars) selling sunscreen to a vampire to
entry.txt in the output directory.

Output directory resolution: argv[1] if given, else the
MAKEFUN_OUTPUT_DIR environment variable, else /output.
Standard library only, no network, fully deterministic.
"""

import os
import sys

ENTRY = (
    "She only does lunch dates, and you're a vampire who's faked food "
    "poisoning since 1823 \u2014 one bottle of this and you can finally "
    "meet her at noon without becoming a campfire story."
)


def main(argv):
    if len(argv) > 1:
        out_dir = argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
