"""Writes the bed's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I read your calendar, saw what today had planned for you, and did "
    "the only kind thing a bed can do: I kept you. The cold floor can wait."
)


def main() -> None:
    # Gate: one line of 1-280 characters, not only white space.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
