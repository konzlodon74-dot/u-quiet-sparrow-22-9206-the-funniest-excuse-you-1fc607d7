"""One-line excuse for oversleeping, written to /output/entry.txt."""

import os

LINE = (
    "I didn't oversleep; I attended an emergency meeting in my dreams "
    "and the agenda ran long."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
