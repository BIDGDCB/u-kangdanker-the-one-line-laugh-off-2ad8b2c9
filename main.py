#!/usr/bin/env python3
"""The One-Line Laugh-Off.

Writes a single funny line to /output/entry.txt. The joke: confiding
in a smart speaker, only to find the ads understand you better than
your therapist — and listen more.
"""

import os

LINE = (
    "I told my smart speaker a secret, and now my ads know me better "
    "than my therapist — and honestly, the ads listen more."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly what we wrote.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt mismatch after write"


if __name__ == "__main__":
    main()
