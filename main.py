#!/usr/bin/env python3
"""Customs: one word for a Wi-Fi connection that inspects every download.

The joke works because the connection is not simply slow in the ordinary
sense of a weak signal or a distant router. It behaves like a border post
where every packet has to stop, unpack its bags, and explain itself before
it is allowed through. A small file arrives at the desk, joins a queue of
other small files, and waits while an invisible officer turns each page
over slowly, as if a two-megabyte update might be smuggling something far
larger inside its luggage.

That is why the word fits better than plain labels such as slow, laggy, or
sleepy. Those words describe speed, but they do not describe the peculiar
feeling of being processed. Here the download bar does not glide; it
advances in little official steps. It pauses at a percentage, seems to
consult a colleague, moves a fraction, then pauses again for reasons that
are never announced. Nothing is refused outright. Everything is merely
examined first, questioned second, and released only when the stamp comes
down.

Anyone who has watched a progress bar hesitate at ninety-nine percent will
recognise the scene. The file is technically almost home, yet it still has
one final desk to clear. The browser says a few seconds remain, the router
blinks with bureaucratic calm, and the user stands there holding a digital
passport, hoping the last inspection will be brief. When the download
finally completes, the relief is out of proportion to the size of the
file, because arrival feels less like delivery and more like permission.

The three verbs in the entry carry the whole miniature story. Searched
suggests the rummaging pause at the start, when nothing seems to move.
Questioned suggests the middle stretch, where the connection keeps asking
for one more moment, one more check, one more silent verification.
Released supplies the ending: the gate opens, the file walks through, and
for a brief instant the network pretends this was all perfectly normal.

There is also a quiet truth about modern connectivity hiding inside the
humour. We rarely experience raw speed directly; we experience waiting,
uncertainty, and the small negotiations between devices, providers, and
servers. A fast connection disappears from attention, while a hesitant
one acquires a personality. Giving that personality a single occupational
name makes the frustration easier to laugh at. The router is no longer a
plastic box with blinking lights. It is a checkpoint with opening hours,
moods, and a suspicious interest in every parcel.

So the entry keeps the explanation deliberately short. One word names the
institution, and the brief note after it walks the reader through the
queue. No technical vocabulary is needed, because the metaphor translates
bandwidth into a scene everyone has endured in some form: standing in
line, watching strangers get waved through, and wondering why your own bag
always needs a second look. The download eventually arrives, of course.
It simply has to clear Customs first.

A final detail makes the comparison stick: the queue is invisible, so the
imagination fills it in. Perhaps a huge video is ahead of your tiny
document, answering questions about its destination. Perhaps your own
file has been pulled aside for a random check. Either way, the word turns
an abstract delay into a place, a desk, and a stamp that has not landed
yet, which is exactly how this Wi-Fi feels right now.
"""

import os

ENTRY_TEXT = "Customs — my downloads get searched, questioned, then released."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
