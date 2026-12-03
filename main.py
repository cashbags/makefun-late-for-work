"""Late-for-work excuse entry for make.fun.

Writes one fixed line to /output/entry.txt: an apology for being late
whose cause is a building facial-recognition system mistaking the speaker
for their own twin and calling security. The program takes no input,
reads no clock and has no branches, so every run produces byte-identical
output.

Verified replay: /output/entry.txt sha256
27573bbc2cfd921cdad5691604f058cd83bca2ec7ac7f6e4750b544b6610b2e1 (96 bytes),
identical across two local runs before this comment was added.

Design (see DESIGN.md): the line names the lateness outright, names the
workplace, carries one concrete mechanism, and escalates twice in the
last beat — twin, then security. It stays clear of the banned lanes
(traffic, alarm clock, flat tyre, dead battery, oversleeping).
"""

import os

LINE = ("Sorry I'm late \u2014 my building's facial recognition decided "
        "I'm my own twin and called security.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 120


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
