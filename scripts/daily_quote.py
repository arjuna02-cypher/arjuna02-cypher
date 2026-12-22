"""Rotate the Tony Stark quote in README.md once per day.

Used by .github/workflows/daily-quote.yml so the profile feels alive.
"""

from datetime import date
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- QUOTE_START -->"
END = "<!-- QUOTE_END -->"

QUOTES = [
    "I am Iron Man.",
    "Sometimes you gotta run before you can walk.",
    "Genius, billionaire, playboy, philanthropist.",
    "What is the most important step a man can take? It's not the first one, it's the next one.",
    "If you can't do something simple, you shouldn't be doing anything complex.",
    "My armor is like ten thousand tweezers.",
    "I've successfully completed the trial of bleeding.",
    "You know, I've been trained to use a sword, but I have no idea how to stab someone through a screen.",
    "The truth is... I'm a lost cause. But that's not a bad thing.",
    "JARVIS, sometimes you gotta run before you can walk.",
]


def quote_for_today(day=None):
    day = day or date.today()
    return QUOTES[day.timetuple().tm_yday % len(QUOTES)]


def update_readme(path=README, day=None):
    text = path.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("Quote markers not found in README.md")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    new_block = f'\n> *"{quote_for_today(day)}"* — Tony Stark\n'
    path.write_text(before + START + new_block + END + after, encoding="utf-8")
    return quote_for_today(day)


if __name__ == "__main__":
    print("Quote of the day:", update_readme())
