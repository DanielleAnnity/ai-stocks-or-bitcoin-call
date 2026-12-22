"""AI stocks or Bitcoin over the next 12 months: one committed call, 180 characters at most.

The line goes to /output/entry.txt; set OUTPUT_DIR to write it somewhere else.
"""

import os
from pathlib import Path

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months. "
    "AI labs borrow in human years to buy machines that age in dog years."
)
LIMIT = 180


def publish(text: str) -> Path:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.txt"
    dest.write_bytes(text.encode("utf-8"))
    return dest


def commits(line: str) -> bool:
    """Names both sides, says which wins over 12 months, no hedge words, fits 180."""
    hedges = ("might", "may ", "could", "perhaps", "either")
    has_sides = "AI stocks" in line and "Bitcoin" in line and "12 months" in line
    return has_sides and " will beat " in line and not any(h in line for h in hedges) and len(line) <= LIMIT


if __name__ == "__main__":
    if not commits(CALL):
        raise SystemExit("the call must name both sides, pick one for 12 months and fit 180 characters")
    publish(CALL)
