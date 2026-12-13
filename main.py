"""Write the unsendable one line to the boss to entry.txt."""

import os
from pathlib import Path

LINE = (
    "You moved my deadline up three days in a meeting I wasn't "
    "invited to; the 'visibility' you praised was me finding out "
    "from someone else's screenshot."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only white space.
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-200 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
