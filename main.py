"""One line: the worst advice I ever actually followed."""

import os

LINE = (
    "'Just be yourself' at the job interview — myself brought a kazoo, "
    "and HR has not called since"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
