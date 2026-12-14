"""Write one alarm-clock excuse line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "You hit snooze so fast I assumed we were rehearsing."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest_dir = Path(output_dir())
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
