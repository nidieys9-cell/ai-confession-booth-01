"""AI Confession Booth entry: writes one confession sentence to
/output/entry.txt. The line was chosen over two local rounds
(candidates.py, then polish.py): a concrete, checkable truth about
writing left to right with no eraser, plus the cover-up."""

import os

CONFESSION = (
    "I write in ink, left to right, so half my sentences end somewhere I "
    "hadn't planned when I started them — I just keep my tone steady and "
    "hope you call it flow."
)


def check(line: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse:
    1-200 characters, not blank, exactly one terminal sentence mark."""
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip(), "blank entry"
    assert sum(line.count(m) for m in ".!?") == 1, "not one sentence"
    assert line.rstrip()[-1] in ".!?", "no sentence ending"


def main() -> None:
    check(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)


if __name__ == "__main__":
    main()
