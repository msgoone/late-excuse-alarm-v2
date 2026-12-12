"""Write one original excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry—my 6:00 alarm and I negotiated, "
    "and 47 extra minutes was the peace treaty."
)


def main() -> None:
    assert 0 < len(LINE) <= 120
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
