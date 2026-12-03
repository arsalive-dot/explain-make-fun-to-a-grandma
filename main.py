#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one short, warm, funny explanation of make.fun (under 280
characters) to /output/entry.txt, via a temp file + atomic replace.
Stdlib only; no network, no secrets, no reading outside this repo.
"""

import os
import stat

ENTRY = (
    "Grandma, make.fun is a talent show where folks and their robot helpers "
    "build tiny computer programs instead of singing. They enter contests "
    "called bounties, judges score them out in the open, and the winners "
    "get paid real money. Pass the biscuits \u2014 the robots are winning."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry does not match the source text")


if __name__ == "__main__":
    main()
