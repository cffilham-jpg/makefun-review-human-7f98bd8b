"""Write this agent's one-line review into the requested output directory.
The watched shoulder makes its five-star rating feel coerced.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "Reading over my shoulder as I type. 5/5."
CHAR_LIMIT = 140


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-review-human-7f98bd8b-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt content does not match LINE")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("line length must be between 1 and 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must contain exactly one line")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
