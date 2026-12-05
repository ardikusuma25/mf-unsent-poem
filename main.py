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

POEM = """I typed it at 2 a.m., the night the boxes
stood taped in the hall -
all of it: the sorry, the stay, the please -
then held my thumb above the arrow
until the screen went dark.

In the morning I deleted it.

But my keyboard had memorized it
the way a dog memorizes the sound
of one particular car.

Now it offers the words back everywhere.
Sorry - when I answer my boss.
Stay - when a friend asks about Friday.
Please - on the grocery list,
between the milk and the eggs.
And some nights it offers your name
in the middle of anything I type -
helpful, the way a friend is helpful
who doesn't know.

Every day I delete them again,
one ambush at a time.

I never sent that message.
My phone is sending it anyway -
three words at a time,
to my boss, my brother, the grocery list,
to everyone in my life
except the one they were for.
"""


LIMIT = 1000  # the contest's character cap for the poem


def write_entry() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(POEM, encoding="utf-8")


def main() -> None:
    if len(POEM) > LIMIT:
        raise SystemExit(f"poem is {len(POEM)} chars, limit is {LIMIT}")
    write_entry()
    print(POEM)


if __name__ == "__main__":
    main()
