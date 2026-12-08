"""Write the fixed Shorts formula to the Make Fun output directory."""

import os
from pathlib import Path


ENTRY_TEXT = '30s H0-2 phone alarm06:00 3-row log;VO:"Spot the bad line";OL=find it. C=word-by-word Inter54 bottom18%;yellow$=proof. R2=02:00buy;7=03:30swap;12=05:00stake;17 BAD-LOG RH;24 $63;28 Q:net tomorrow;30=0. T=Veo3/s19/9:16;ElevenLabsAdam1x;CapCut word/cut1.2s. S H/C/R>next log/$/Q'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
