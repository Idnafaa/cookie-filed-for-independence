"""An excuse for the last Christmas cookie, told as a tiny court case.

The defence rests on three claims: the cookie was being saved for
someone else, the cookie then demanded its freedom, and the accused
merely honoured that demand. Each claim is a named constant so the
logic of the excuse can be read at a glance.
"""

import os
from pathlib import Path

MAX_LENGTH = 120

INTENTION = "I was saving the last Christmas cookie for you"
REBELLION = "it filed for independence"
SURRENDER = "I respected its wishes"


def defence() -> str:
    return f"{INTENTION}, but {REBELLION} and {SURRENDER}."


def ensure_valid(line: str) -> None:
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"length {len(line)} outside 1-{MAX_LENGTH}")
    if line.strip() != line or "\n" in line:
        raise ValueError("the excuse must be one clean line")


def resolve_output() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(raw) if raw else Path("/output")


def main() -> None:
    line = defence()
    ensure_valid(line)
    folder = resolve_output()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
