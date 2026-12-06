#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — a make.fun entry.

Writes one brutal line roasting our Wi-Fi to /output/entry.txt.
Pure standard library.
"""

import os

# Our Wi-Fi: full bars, zero internet, and a router that only loves
# one corner of the flat. One line, 157 characters, within the 180 cap.
LINE = (
    "My Wi-Fi shows full bars and loads nothing \u2014 it's not a network, "
    "it's a screensaver with commitment issues, and the router only loves "
    "one corner of the flat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: the gate refuses anything but 1-180 non-blank chars.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
