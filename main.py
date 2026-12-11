"""Write the make.fun entry text."""

import sys
from os import environ
from pathlib import Path

TEXT = "1 percent. The cursor is still blinking like it has somewhere to be."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", environ.get("OUTPUT_DIR", "/output")))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
