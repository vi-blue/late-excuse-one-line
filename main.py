"""Entry for the make.fun text bounty: the funniest one-line late excuse.

Writes the line to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output). One single sentence, as the brief asks: left early, and
still managed to forget the keys, the wallet, and the dignity en route.
"""
import os
from pathlib import Path

TEXT = "Sorry I'm late: I left early, remembered my keys at the station, my wallet at home, and my dignity somewhere in between."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
