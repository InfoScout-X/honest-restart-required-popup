"""Restart Required to Update: The Honest One-Line Popup.

One line, at most 199 characters: the brutally honest restart popup,
admitting the update changes nothing noticeable, threatening the
40 unsaved tabs, and offering the two buttons every user recognises.
Gate: /output/entry.txt, UTF-8, 1-199 characters, not only whitespace.
Revised: second button carries the punchline, as tradition demands.
"""

import os

TEXT = "Restart required: this update changes nothing you'll notice, but it will eat your 40 unsaved tabs. [Restart now] [Remind me mid-presentation, as is tradition]"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
