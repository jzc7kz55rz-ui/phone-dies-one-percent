"""Send one last joke before the battery gives up."""

from pathlib import Path

LAST_WORDS = "At 1%, my phone becomes a hospice patient with one wish: let me send 'omw' before the charger across the room becomes a rumor."
LIMIT = 140


def checked_words():
    text = LAST_WORDS.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("last words must fit the gate")
    return text


def send():
    inbox = Path("/output/entry.txt")
    try:
        inbox.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        inbox = Path("entry.txt")
    inbox.write_text(checked_words(), encoding="utf-8")


if __name__ == "__main__":
    send()
