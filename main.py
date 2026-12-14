#!/usr/bin/env python3
"""Write the one-line oversleeping excuse entry (111 chars, gate 1-120)."""
import os

ENTRY = (
    "My smartwatch gave my sleep a 42, so I stayed in bed doing "
    "extra credit until it was proud of me. It never was."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
