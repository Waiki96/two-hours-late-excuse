# Two Hours Late, One Perfect Excuse (make.fun bounty u-namduong-dev1809-...-ec3588d3).
# This program hands in the entry text: one short message to the boss after oversleeping,
# under 25 words, written to /output/entry.txt. Outside the grader, MAKEFUN_OUTPUT_DIR
# stands in for /output (the same convention the make.fun game kits use).
import os

# The excuse: one short message to the boss after oversleeping two hours.
# Kept under 25 words and 180 characters so it passes the bounty's length gates.
TEXT = "Sorry I'm late, boss. I dreamed I was already at work, and it was going so well I stayed."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
