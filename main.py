"""One Line: The Worst Advice You Ever Actually Followed.

Writes one single confessional line to /output/entry.txt and prints
it to stdout.

The joke: "fake it till you make it" sounds like harmless career
advice until the confession reveals where it landed -- a lifeguard
who cannot swim. The whistle line lands last: total confidence in
the one part of the job that saves nobody. Specific advice, clear
damage, self-incriminating twist.

Revision: re-read against the 140-character cap; the line fits
with margin, so it stays exactly as written.
"""

import os

LINE = (
    "I followed 'fake it till you make it' all the way to lifeguard "
    "\u2014 I can't swim, but nobody blows a whistle with more confidence."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
