"""Write one eerily plausible prediction for everyday life in 2030."""

import os
from pathlib import Path

LINE = (
    "By 2030, a G7 country will require banks "
    "to offer a deepfake scam refund."
)
MAX_CHARS = 180


def write_entry() -> Path:
    if LINE != LINE.strip() or not LINE or len(LINE) > MAX_CHARS:
        raise ValueError("line must be trimmed and at most 180 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.isascii():
        raise ValueError("line must be plain ASCII text")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry.txt.tmp"
    staging.write_text(LINE, encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"{len(LINE)} chars: {LINE} -> {written}")
