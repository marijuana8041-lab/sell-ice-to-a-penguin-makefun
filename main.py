"""make.fun entry: Sell Ice to a Penguin in One Line.

Writes one line of at most 199 characters that sells ice to a penguin,
to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "Forget the iceberg \u2014 this cube is small-batch, hand-chilled, and melts into a private plunge pool. You\u2019re not buying ice, you\u2019re buying the only air conditioner that doubles as a drink."

MAX_CHARS = 199


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
