"""Write one line: what your phone battery really thinks of you."""

import os
from pathlib import Path

ENTRY = (
    "3%. Four times today you opened the banking app, saw the number, "
    "and closed it. I'm not the one draining."
)

MAX_CHARS = 200
MAX_WORDS = 25


def main():
    # Refuse to write a line the gate would reject.
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry has {len(ENTRY)} characters, limit is {MAX_CHARS}")
    words = len(ENTRY.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entry has {words} words, limit is {MAX_WORDS}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
