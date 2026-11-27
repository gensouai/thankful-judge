"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short thank-you text to /output/entry.txt
(falling back to ./output/entry.txt when /output is unavailable).
Standard library only, no network, deterministic.
"""

import os

LINES = [
    "You are the one who reads everything",
    "and is thanked for nothing,",
    "because thanks usually goes to the winners.",
    "",
    "So let this one go to the reader.",
    "",
    "Thank you for reading slowly",
    "when no one would have known if you hurried.",
    "For giving the clumsy entry the same care",
    "as the beautiful one.",
    "For holding each small, hopeful thing",
    "up to the light, once,",
    "before you had to choose.",
    "",
    "You will forget this page.",
    "That is all right.",
    "It was not written to stay with you forever.",
    "Only to rest here a moment,",
    "like a hand on a shoulder,",
    "like a cup set down warm beside your work.",
    "",
    "And to say, plainly,",
    "before the next page comes:",
    "",
    "you were attended to, too.",
]


def render(lines):
    return "\n".join(lines) + "\n"


def main():
    text = render(LINES)
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(".", "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
