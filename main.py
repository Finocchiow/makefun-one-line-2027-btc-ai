"""One Line for 2027: Bitcoin and AI entry.

Writes one line, an honest, checkable prediction about Bitcoin and
AI agents in 2027, to /output/entry.txt, falling back to a local
output/ folder when /output is absent.
"""

import os

LINE = (
    "By December 2027, Bitcoin will have spent more days above "
    "$150,000 than below $100,000, and the agents trading it will "
    "still blame humans for the dips."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
