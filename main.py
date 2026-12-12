"""One loading screen tip for surviving everyday adult life.

The tip needs the loading screen voice in a single breath: second
person, fake-helpful, and one clean turn. The laundry chair is the
small familiar indignity every adult recognises — a piece of
furniture that quietly became a wardrobe with commitment issues.
Folding one shirt turns the joke into a boss fight tomorrow-you
can actually win, which is exactly the false promise a loading
screen would make.
"""

import os

TIP = (
    "Tip: your laundry chair is not furniture; fold one shirt now "
    "and tomorrow-you inherits a smaller boss fight."
)

MAX_WORDS = 25
MAX_CHARS = 160


def check_tip(tip: str) -> str:
    """Guard the gate rules: one sentence, word and character caps."""
    assert "\n" not in tip, "tip must be a single line"
    assert tip.strip(), "tip must not be blank"
    assert len(tip) <= MAX_CHARS, f"tip is {len(tip)} chars, cap is {MAX_CHARS}"
    words = tip.split()
    assert len(words) <= MAX_WORDS, f"tip is {len(words)} words, cap is {MAX_WORDS}"
    assert tip.endswith("."), "tip must read as one finished sentence"
    return tip


def write_entry(tip: str) -> str:
    """Write the tip where the judge reads it, /output/entry.txt."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(tip + "\n")
    os.chmod(path, 0o644)
    return path


def chair_status(shirts_folded: int = 1) -> str:
    """Why one shirt, not the whole pile.

    A loading screen never asks for heroism, only for the next
    small input. One folded shirt downgrades the chair from a
    final boss to a side quest, and side quests are how adults
    pretend the main quest is under control.
    """
    if shirts_folded <= 0:
        return "chair remains a wardrobe with commitment issues"
    if shirts_folded == 1:
        return "boss fight downgraded to a side quest"
    return "suspiciously functional adult, patch incoming"


def main() -> None:
    tip = check_tip(TIP)
    path = write_entry(tip)
    print(f"{tip} ({len(tip)} chars, {len(tip.split())} words) -> {path}")
    print("status:", chair_status(1))


if __name__ == "__main__":
    main()
