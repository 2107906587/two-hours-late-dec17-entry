"""Two Hours Late, One Perfect Excuse.

A tiny program for a one-line make.fun entry: the text message you
send your boss after waking up two hours late. The joke is kept to
one concrete scene -- three alarms starting at 7:30, a 9:47 login,
and yesterday's shirt -- with the confession saved for the end.
"""

import os

# The entry itself: one line, under 25 words and 180 characters.
# Specific times and a specific alarm count make the confession
# feel like something a flustered person would really send.
LINE = (
    "Boss, I'm so sorry: my 3 alarms started at 7:30, I slept "
    "through every one, and I'm logging on at 9:47 in yesterday's shirt."
)


def main() -> None:
    """Write the line to /output/entry.txt and print it."""
    output_path = "/output/entry.txt"
    # Make sure the output directory exists before writing.
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
