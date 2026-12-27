"""Typing Dots, Then Nothing — make.fun bounty entry.

Writes one line (at most 140 characters) to /output/entry.txt: the
thought while watching someone type, then stop, with one personal
detail from the writer's own evening.
"""

import os

LINE = (
    "He typed so long I reheated my tea twice; then the dots vanished, "
    "like even his keyboard said, \"Let's sleep on it.\""
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "must be one line"
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
