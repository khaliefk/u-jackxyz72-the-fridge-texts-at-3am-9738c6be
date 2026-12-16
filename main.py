"""Write the fridge's 3am text to entry.txt.

Four beats, no wasted clause: the timestamp, the evidence, the
fridge lighting up for its owner, and the needy demand it ends on.
"""

import os

BEATS = (
    "3:07am.",
    "shredded cheese by the handful, no plate.",
    "i lit up for you.",
    "say i'm your favorite. lie if you have to.",
)


def text_message():
    line = " ".join(BEATS)
    if not line.strip() or "\n" in line or len(line) > 160:
        raise ValueError(f"entry must be one line of 1-160 chars, got {len(line)}")
    return line


def write_entry(line):
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(line)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    message = text_message()
    path = write_entry(message)
    print(f"wrote {len(message)} chars to {path}: {message}")
