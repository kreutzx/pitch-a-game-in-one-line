"""Entry for Pitch a Game in One Line.

GRAVEYARD SHIFT: night janitor of a haunted arcade — every
cabinet you clean lets one ghost finish its game and move on.
"""

import os

ENTRY_TEXT = "GRAVEYARD SHIFT: you're the night janitor of a haunted arcade — every cabinet you clean lets one ghost finally finish its game and move on."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
