"""make.fun entry: The Funniest One-Line Excuse Your Alarm Clock Gave.

Writes one line to /output/entry.txt: the alarm clock's excuse, in its
own voice. Gate: 1-200 characters, single line, English.

The judge rewards concrete alarm-clock detail, wit and quotability.
Instead of the usual dead-battery or snooze-button excuse, this clock
has taken matters into its own hands: thrown across the room once too
often, it has relocated under the dresser, where it still rings at
seven but safely out of throwing range. The excuse is also a small
act of self-preservation, which gives the clock a wounded, deadpan
voice and a twist that lands on the last clause. Checked at 120
characters, inside the 200-character gate.
"""

import os

LINE = (
    "After you threw me across the room, I moved under the dresser; "
    "I still ring at seven, just where mornings can't hurt me."
)

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of range 1-200"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
