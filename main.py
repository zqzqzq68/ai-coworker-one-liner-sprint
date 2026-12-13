"""Write the one-liner entry to /output/entry.txt."""

import os

LINE = (
    "My AI coworker never calls in sick \u2014 it just shows up "
    "as three different people, all named Kevin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
