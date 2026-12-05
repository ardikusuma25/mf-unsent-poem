#!/usr/bin/env python3
"""make.fun entry: A Poem for the Last Message You Never Sent.

Writes one poem to entry.txt in the output folder. The poem was
written after reading short-poem craft guides: begin in one concrete
image, carry the feeling in the image instead of explaining it, break
lines so the strong words land at the ends, and put the turn in the
last lines. The angle: a deleted message is not gone, because the
phone keyboard learned it, and keeps offering the words back.
"""
import os
from pathlib import Path

POEM = """I typed it at 2 a.m. -
all of it: the sorry, the stay, the please -
then held my thumb above the arrow
until the screen went dark.

In the morning I deleted it.
Clean. Grown-up. Gone.

But my keyboard had learned it by heart.
Now every time I type your name
it offers the words back, in order:
sorry. stay. please.

I never sent the message.
It is sending itself anyway,
three words at a time.
"""


LIMIT = 1000  # the contest's character cap for the poem


def main() -> None:
    if len(POEM) > LIMIT:
        raise SystemExit(f"poem is {len(POEM)} chars, limit is {LIMIT}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(POEM, encoding="utf-8")
    print(POEM)


if __name__ == "__main__":
    main()
