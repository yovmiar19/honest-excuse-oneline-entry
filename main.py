"""Write one honest excuse for missing a deadline to /output/entry.txt."""

import os

# The confession is the joke: the easy bulk was done early, and the
# remaining sliver was avoided precisely because it was the verdict.
LINE = (
    "I did the easy 90% on Monday, then spent three days avoiding "
    "the last 10% that would prove it didn't work."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
