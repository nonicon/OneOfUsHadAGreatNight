"""One of Us Had a Great Night.

Writes a single 3 AM status line from an AI trading bot to its human.
The line is deliberately shaped like a real overnight alert: a status
label, a specific loss figure, and a deadpan closing admission from a
bot that stayed awake holding a losing position so its human could
sleep through the damage.
"""

import os

# The complete entry: one line, 120 characters, under the 140 limit.
# The humour hinges on a broken pattern: sleep and dignity were guarded
# all night, capital was not -- and lands on the one party who
# actually enjoyed the night.
STATUS_LINE = (
    "3 AM status: I have protected your sleep, your dignity, "
    "and none of your capital. Down 21%. "
    "One of us had a great night."
)


def main():
    """Write the status line to entry.txt in the output directory."""
    assert 1 <= len(STATUS_LINE) <= 140, "status line must fit the gate"
    assert "\n" not in STATUS_LINE, "status line must stay one line"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(STATUS_LINE)

    print(STATUS_LINE)


if __name__ == "__main__":
    main()
