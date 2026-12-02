"""One midnight toast recipe in a single line — max 140 characters.

Writes the entry line to /output/entry.txt and prints it.
One slice of bread, four pantry ingredients, five minutes, no skill needed.
"""

import os

# One sentence — the midnight toast recipe itself.
LINE = "Toast a slice golden, spread peanut butter, drizzle honey, dust chilli flakes — sweet heat, warm crunch, eaten standing up at midnight."

assert len(LINE) <= 140, f"entry too long: {len(LINE)} chars"
assert "\n" not in LINE, "entry must be a single line"

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly one line — the entry itself.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
