"""Encore Elevator: a one-line excuse for turning up late.

Writes a single sentence -- one excuse, under 140 characters --
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when that is set, which
is how the entry is verified locally).

The line was picked to beat rival excuses head to head: it opens as a
believable mishap, then flips into a deliberate choice -- the delay
becomes staying to hear the music -- and it still holds up on a second
read, because being trapped in an elevator with a stranger is an everyday
misfortune and lingering for one more song is exactly the sort of small,
human choice someone arriving late would own up to.

Standard library only: no third-party packages, no network access.
"""

import os
from pathlib import Path

# One sentence, 126 characters. A believable mishap with a sharp turn:
# the lateness is not the elevator's fault, it is the encore's.
EXCUSE = (
    "Sorry I'm late \u2014 the elevator got stuck between floors with a man "
    "practicing saxophone, and honestly, I stayed for the encore."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
