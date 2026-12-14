#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one line, in the alarm clock's own voice, to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, else /output).

Drafts considered:
- "Sorry, I saw you sleeping so peacefully I filed for unemployment instead."
- "My battery died at 6:59, which is still more punctual than you've ever been."
- "I tried to wake you, but you hit snooze so hard I now identify as a snooze button."
- "You set me for 7, snoozed till 9, then blamed me -- I'm a clock, not your parole officer."
- "Alarm clocks don't oversleep; we just get ghosted by people who set us with confidence at midnight."

Chosen line: concrete alarm-clock detail (ringing at seven, nine snoozes,
being thrown across the room) and the twist at the end -- the clock
switches sides and roots for the pillow.
"""

import os
import stat

LINE = (
    "I rang at seven, you snoozed me nine times and threw me across "
    "the room \u2014 after that, I started rooting for the pillow."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads outputs as another user: file world-readable only.
    # Never chmod the output directory itself.
    os.chmod(output_path, 0o644)
    # Sanity check what we wrote: byte-exact, world-readable, one line,
    # 1-200 characters (the gate), not only white space.
    with open(output_path, "rb") as f:
        raw = f.read()
    assert raw == (LINE + "\n").encode("utf-8"), "entry bytes differ from LINE"
    assert stat.S_IMODE(os.stat(output_path).st_mode) == 0o644, (
        "entry.txt must be mode 0644 so the grader can read it"
    )
    line = raw.decode("utf-8").rstrip("\n")
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters, must be 1-200"
    assert line.strip(), "entry must not be only white space"
    print(LINE)


if __name__ == "__main__":
    main()
