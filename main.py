"""The dying laptop's last words, as one short, sharp line.

The joke is built from a laptop-only trait, overheating, flipped
into a fake good-news / bad-news report: the heat stopping is not
a fix, it is the tell that the machine has died. The "At 1%:"
opening puts the speaker at its last percent of battery, so no
setup is needed before the twist.
The voice is resigned and sarcastic, the punchline lands in the
second sentence, and the line stays short and plain on purpose.
Keeping it to one short line makes it read like a real last
message from the machine, not a joke explained afterwards.

The program writes exactly that line, with no trailing newline,
to /output/entry.txt, using only the Python standard library.
"""

from pathlib import Path

LINE = "At 1%: good news, I finally stopped overheating. Bad news, I'm dead."
MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Validate the line, then write it to the required path."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    if LINE.strip() == "" or "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single non-blank line")
    if LINE != " ".join(LINE.split()):
        raise ValueError("line must use single spaces between words")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
