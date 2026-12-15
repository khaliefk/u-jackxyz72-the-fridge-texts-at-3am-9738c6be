"""Fridge texts at 3am: write the one-line entry to output/entry.txt."""

import os


# The four beats of the text: opener, visit count, contents, closing.
def pieces():
    opening = "u up?"
    visit = "fourth" + " visit " + "tonight."
    contents = ", ".join(["still just pickles", "eggs", "and hope."])
    closing = " ".join(["i", "checked", "with", "you", "every", "time."])
    return [opening, visit, contents, closing]


def compose():
    text = " ".join(pieces())
    # Entry must stay a single line within the length limit.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 160:
        raise ValueError(len(text))
    return text


def destinations():
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")


def save(text):
    last_error = None
    for target in destinations():
        folder = os.path.dirname(target)
        try:
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text)
            return target
        except OSError as err:
            last_error = err
    raise last_error


def run():
    save(compose())


if __name__ == "__main__":
    run()
