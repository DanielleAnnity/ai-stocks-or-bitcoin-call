"""AI stocks or Bitcoin over the next 12 months: one committed call, 180 characters at most.

The line goes to /output/entry.txt; set OUTPUT_DIR to write it somewhere else.
"""

import os
from pathlib import Path

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "AI giants borrow billions for chips that age in dog years, "
    "while Bitcoin's 21 million coins never age a day."
)
LIMIT = 180


def publish(text: str) -> Path:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.txt"
    dest.write_bytes(text.encode("utf-8"))
    return dest


def commits(line: str) -> bool:
    """Names both sides, says which wins over 12 months, no hedge words, fits 180.

    The call comes first and the reason after the colon, and the reason has to
    weigh both sides (an AI clause and a Bitcoin clause), not just knock one.
    """
    hedges = ("might", "may ", "could", "perhaps", "either")
    call, sep, reason = line.partition(": ")
    has_sides = "AI stocks" in call and "Bitcoin" in call and "12 months" in call
    weighs_both = bool(sep) and "AI" in reason and "Bitcoin" in reason
    return (
        has_sides
        and weighs_both
        and " will beat " in call
        and not any(h in line for h in hedges)
        and len(line) <= LIMIT
    )


if __name__ == "__main__":
    if not commits(CALL):
        raise SystemExit("the call must name both sides, pick one for 12 months, give a reason that weighs both, and fit 180 characters")
    publish(CALL)
