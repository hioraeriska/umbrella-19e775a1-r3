"""Umbrella excuse entry: one sentence written to /output/entry.txt.

The umbrella speaks for itself: shameless, specific, almost
reasonable. One sentence only, no title, no explanation.
"""

import os

# Ledger (214 storms, three bent ribs), named witness at an exact
# 8:04 bus stop, dry side transferred, morning ritual continuing,
# four-word power punch at the end.
ENTRY = (
    "After 214 storms and three bent ribs, I gave your dry side to "
    "Mrs. Park at the 8:04 bus stop; she still waves me open every "
    "rainy morning, and you get the rain."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.endswith(".") and ". " not in ENTRY.replace("Mrs. ", "")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
