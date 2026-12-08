#!/usr/bin/env python3
"""Write one short joke about office life to entry.txt."""

import os
from pathlib import Path

LINE = (
    'Our office fridge gets cleaned out every Friday, so I label my '
    'leftovers "HR investigation" and they have survived three '
    "cleanouts untouched."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry text must be 1 to 280 characters, got {len(text)}")
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return text


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (text + "\n").encode("utf-8")
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as fh:
        fh.write(payload)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)  # atomic rename within the output directory
    if path.read_bytes() != payload:
        raise OSError(f"read-back mismatch for {path}")


if __name__ == "__main__":
    main()
