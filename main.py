#!/usr/bin/env python3
"""Write the One Packet, One Genius Upgrade one-liner to output/entry.txt.

No network, no input, no randomness: the same line every run.
Stdlib only, so it runs in the grader's sandbox (python3.13, no network,
read-only /bot, writable MAKEFUN_OUTPUT_DIR, 60 s wall budget).
"""
import os

ENTRY = "Melt a knob of butter until it foams nut-brown and smells of toasted hazelnuts, then toss it through the noodles until every strand gleams gold."

# The competition asks for one vivid sentence naming the single best
# real-world upgrade that turns a packet of instant noodles into a
# restaurant-grade bowl: brown butter. A knob of butter, a hot pan, a
# minute of watching it foam amber — a restaurant technique any home
# cook can do tonight, past the obvious egg, cheese or chili oil.
ENTRY_MAX_CHARS = 180


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-180 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    # The upgrade must be the one named trick (brown butter) and stay
    # past the obvious additions the brief rules out.
    assert "butter" in ENTRY, "entry must name the butter upgrade"
    assert "nut-brown" in ENTRY, "entry must name the brown-butter turn"
    for obvious in ("egg", "cheese", "chili oil"):
        assert obvious not in ENTRY.lower(), "entry must skip the obvious: " + obvious
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
