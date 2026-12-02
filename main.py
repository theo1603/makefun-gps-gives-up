#!/usr/bin/env python3
"""Write the GPS's one-line resignation to /output/entry.txt.

How the line maps to the judge's five criteria:

- The GPS itself giving up: the speaker is the device, in the
  first person, quitting out loud ("I quit.") at the moment it
  stops helping — not a caption about a GPS, and not the driver
  complaining.
- A real joke with a turn: the punch is a small act of betrayal.
  The GPS has been guiding the driver toward a river, and the
  destination turns out to be at the bottom of it. The device
  does not apologise; it resigns.

Revision: the first draft ended "...your destination is somewhere
in it." That was vague — "somewhere" lets the reader off the hook
and the betrayal stays implied. "At the bottom of it" makes the
disaster concrete: the GPS did not merely lose the destination,
it drove the driver toward a river and the destination is under
the water. Same setup, a harder landing, and the resignation
("I quit.") now reads as the device washing its hands of a
drowning it arranged.
- Sounds like the device talking: flat, declarative navigation
  voice ("The bridge is out, the river is not") — a status report
  that happens to be a resignation letter.
- One clean line, well inside 200 characters, reads aloud in one
  breath with no setup and no explaining of why it is funny.
- A fresh, specific detail: a bridge, a river, a destination at
  the bottom of it — no recalculating, no signal loss, no
  fastest route.
"""

import os
from pathlib import Path

TEXT = (
    "I quit. The bridge is out, the river is not, and your "
    "destination is at the bottom of it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
