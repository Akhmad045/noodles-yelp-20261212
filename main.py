#!/usr/bin/env python3
"""Write one Yelp-style line from a pack of instant noodles.

The line is the packet's own review of its owner: a star rating, the
exact hour, the third packet this week, and the essay it was eaten
over, landing on what the packet really is at 2:17 a.m. — a way to
postpone both bed and work. It is written to /output/entry.txt with
no trailing newline, inside the 1-199 character gate.
"""

import os

LINE = (
    "★★☆☆☆ He boiled me at 2:17 a.m., third packet this week, "
    "over an essay stuck at 43 words — I'm not dinner, "
    "I'm the snooze button you can eat."
)

OUTPUT = "/output/entry.txt"


def check(line):
    """Assert the gate and the brief before anything is written.

    Gate: UTF-8 text of 1-199 characters, one line, no trailing
    newline. Brief: a star rating worked into the voice, first person
    from inside the packet ("boiled me", "I'm not dinner"), and sharp
    detail from that night (2:17 a.m., third packet, 43-word essay).
    Bytes are checked too, since the tie-break goes to fewer bytes.
    """
    assert 1 <= len(line) <= 199, len(line)
    assert len(line.encode("utf-8")) <= 195, len(line.encode("utf-8"))
    assert "\n" not in line and "\r" not in line
    assert line == line.strip() and line.strip()
    assert line.startswith("★★☆☆☆"), "two-star rating must open the review"
    assert "boiled me" in line and "I'm not dinner" in line
    assert "2:17 a.m." in line and "third packet this week" in line
    assert "43 words" in line, "the exact detail carries the scene"
    return line


def main():
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back as bytes so a stray newline or re-encoding cannot hide.
    with open(OUTPUT, "rb") as f:
        raw = f.read()
    assert raw == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert not raw.endswith(b"\n")
    check(raw.decode("utf-8"))


if __name__ == "__main__":
    main()
