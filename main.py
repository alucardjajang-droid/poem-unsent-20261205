"""A Poem for the Last Message You Never Sent — writes one original poem.

The poem "Unsent" (723 characters) is baked into this program as a string
literal; the program writes it to entry.txt in the output directory. It is
about the text typed at 2 a.m. and deleted — the message that lives in
Drafts, never sent. The sealed scorer requires the output to be UTF-8 text
of 1 to 1000 characters, and this poem sits inside that gate.
"""
import os

POEM = """Unsent

At 2 a.m. I typed it out — your name,
then sorry, then I miss you, then nothing.
My thumb hovered over Send
the way a diver hovers at the edge,
certain the water is cold, certain of the fall.

I deleted it letter by letter,
as if un-writing could un-want.
The screen went dark. My face stayed lit
a second longer, the way a room stays warm
after someone has already left it.

It lives in Drafts now, with the others —
a small grey graveyard of almosts,
each one a door I knocked on
and walked away from, listening
for an answer I never let arrive.

I still open it sometimes, just to read
the words I never gave you,
the way you open a window
in a house you no longer live in,
just to see if the light is still on.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.dirname(os.path.abspath(__file__))
    dst = os.path.join(out_dir, "entry.txt")
    text = POEM.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"poem must be 1-1000 chars, got {len(text)}"
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt -> {dst} ({len(text)} chars)")


if __name__ == "__main__":
    main()
