"""Write the make.fun entry: one funny excuse for being late to work."""

import os

ENTRY = (
    "I shared the lift with the CEO, panicked, got out where she did, and "
    "accidentally sat through a board meeting."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
