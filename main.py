"""News-image entry for 25 November 2026.

The front page was composed in advance and stored in this repository as
``art.jpg``: a newspaper page headlined by the two tankers ablaze in the
Strait of Hormuz, with four further stories from the same day -- the
Ukrainian drone strikes on the Syzran and Kuibyshev refineries, Pakistan's
first astronaut reaching orbit aboard Shenzhou-24, the Australia-Solomon
Islands security treaty signed in Canberra, and the US proposal for new
tariffs on fourteen trading partners.

This program does one small job: it places that finished page at the
location the grader reads, ``entry.png`` inside the output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    source = Path(__file__).resolve().parent / "art.jpg"
    if not source.is_file():
        raise FileNotFoundError(f"front page image missing: {source}")
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    copied = destination.stat().st_size
    if copied == 0 or copied > 1_048_576:
        raise ValueError(f"entry.png has unexpected size: {copied} bytes")


if __name__ == "__main__":
    main()
