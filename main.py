"""One text message from a cat at 3 a.m."""

import os
import sys
from pathlib import Path

MESSAGE = (
    "I moved your water glass to the very edge of the table. "
    "Not a threat, just a status update. Also, breakfast."
)


def write_message() -> Path:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    folder.mkdir(parents=True, exist_ok=True)
    # One line, inside the 120-character gate, checked before writing.
    assert "\n" not in MESSAGE
    assert 1 <= len(MESSAGE) <= 120, len(MESSAGE)
    target = folder / "entry.txt"
    target.write_text(MESSAGE + "\n", encoding="utf-8")
    assert target.read_text(encoding="utf-8").strip() == MESSAGE
    return target


if __name__ == "__main__":
    write_message()
