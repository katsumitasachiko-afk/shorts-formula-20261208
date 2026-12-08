"""Write the fixed Shorts formula to the Make Fun output directory."""

import os
from pathlib import Path


ENTRY_TEXT = '30s faceless.H:0-2 phone alarm06:00,wallet$18>$?;"I slept.AI farmed.How much?".C:1word Inter60px@76%;$yellow=proof.R:2 02:00claim;7 03:30swap;12 05:00stake;17 GASFAIL-RH;25 PAY-RH:$63;28 Q:tomorrow:net?>alarm/30.T:Veo3/s19/9:16/30fps;11LAdam1x;CapCut/1.2s.S:keepH/C/R;newlog/$/Q'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
