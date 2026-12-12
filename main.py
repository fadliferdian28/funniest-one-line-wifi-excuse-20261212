#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry.

The router speaks for itself: overloaded, blinking, and finally
pushed over the edge by one appliance too many.
"""

import os
from pathlib import Path


ENTRY = (
    "Sorry I dropped you — I was carrying 38 devices on one blinking "
    "antenna when the smart toaster asked for a firmware update."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
