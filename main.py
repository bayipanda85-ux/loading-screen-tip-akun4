#!/usr/bin/env python3
"""Loading-screen tip entry.

A good loading tip sounds like the game is helping you while it
quietly judges your life choices. Here the "boss" is not a monster
at all: it is the chair that stopped being a chair somewhere around
the third unfolded shirt. The advice stays deliberately tiny -- one
shirt, right now -- because a loading screen that demanded a full
laundry day would be lying about how progress works.
"""

import os
import re

# Kept as two beats so the turn after the semicolon is easy to see:
# setup (the chair is lying to you), then the smallest possible quest.
BEATS = (
    "Tip: your laundry chair is not furniture;",
    "fold one shirt now and tomorrow-you inherits a smaller boss fight.",
)

WORD_LIMIT = 25
CHAR_LIMIT = 160


def assemble() -> str:
    """Join the beats into the single line that gets judged."""
    return " ".join(BEATS)


def audit(text: str) -> dict:
    """Check every gate rule and return the measurements.

    Rules: one line, one sentence, second person, at most 25 words
    and 160 characters. Raising here is better than shipping a tip
    that a length check would throw away unread.
    """
    words = text.split()
    report = {"chars": len(text), "words": len(words)}
    if "\n" in text or not text.strip():
        raise ValueError("tip must be one non-empty line")
    if report["chars"] > CHAR_LIMIT:
        raise ValueError(f"{report['chars']} chars exceeds {CHAR_LIMIT}")
    if report["words"] > WORD_LIMIT:
        raise ValueError(f"{report['words']} words exceeds {WORD_LIMIT}")
    # One sentence: exactly one full stop, and it closes the line.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("tip must be exactly one sentence")
    if not re.search(r"\byour\b", text):
        raise ValueError("tip must speak to the player in second person")
    return report


def save(text: str, folders=("/output", "output")) -> str:
    """Write entry.txt into the first folder that accepts it.

    The judge mounts /output; on a laptop that directory may exist
    yet refuse writes, so creation succeeding is not enough -- the
    fallback must cover the write itself. The file lands via a
    temporary sibling plus os.replace, so a reader never sees a
    half-written tip.
    """
    last_error = None
    for folder in folders:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            tmp_path = path + ".tmp"
            with open(tmp_path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            os.chmod(tmp_path, 0o644)
            os.replace(tmp_path, path)
            return path
        except OSError as error:  # try the next candidate folder
            last_error = error
    raise last_error


def main() -> None:
    text = assemble()
    stats = audit(text)
    where = save(text)
    print(f"{text} [{stats['chars']} chars, {stats['words']} words] -> {where}")


if __name__ == "__main__":
    main()
