#!/usr/bin/env python3
"""Write the Cat's Out-of-Office entry line to the output directory."""
import os

ENTRY = (
    "Out of office: my human's on vacation and left me in charge of the house, "
    "so your urgent email will be sat on until the can-opener returns."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
