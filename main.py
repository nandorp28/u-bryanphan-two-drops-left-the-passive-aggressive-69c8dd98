"""Write the passive-aggressive coffee machine note to the output folder."""

import os
from pathlib import Path

NOTE = (
    "Thanks for leaving two drops at 9:04. I split them with Dana, "
    "one each, and we're both still standing here, somehow, "
    "waiting for coffee."
)


def main() -> None:
    note = NOTE.strip()
    if not 1 <= len(note) <= 180 or not note:
        raise ValueError("note must be 1-180 characters")
    if "\n" in note or "http" in note or "www." in note:
        raise ValueError("note must be one line with no links")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(note + "\n", encoding="utf-8")
    print(f"wrote {len(note)} characters to {target}")


if __name__ == "__main__":
    main()
