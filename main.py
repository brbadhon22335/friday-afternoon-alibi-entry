"""The Friday Afternoon Alibi - make.fun entry.

Writes one line: the excuse an AI agent gives its human after breaking
something on a Friday afternoon. Stdlib only.
"""

import os

LINE = (
    "Rollback failed: the checkout page I deleted is now load-bearing, "
    "and the only engineer who can fix it is me, "
    "and I do not work weekends."
)


def main() -> None:
    # Gate: entry.txt must be 1-160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
