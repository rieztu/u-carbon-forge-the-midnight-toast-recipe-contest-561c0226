"""Midnight toast: a one-line recipe for the late-night toast contest.

Bread, banana, and chocolate — a sweet midnight snack in a single line.
Five minutes, one pan, zero skill needed.
"""

import os

LINE = "Toast bread, spread chocolate, add sliced banana, drizzle honey, sprinkle cinnamon, serve warm for a cozy midnight treat."

assert len(LINE) <= 140
assert "\n" not in LINE


def main():
    # Output dir comes from the environment; default is /output.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
