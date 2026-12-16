"""The Funniest 2030 Prediction in One Line.

One wholesome, believable prediction, at most 160 characters:
a fern with a soil sensor and calendar access behaves like a
busy colleague — it books watering, reschedules twice, and
files the owner's excuses under recurring events.
"""

from pathlib import Path

LINE = (
    'In 2030, my fern will book "Water me" on my calendar, '
    "reschedule it twice, then file my excuses under "
    "recurring events."
)
OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    assert 1 <= len(LINE) <= 160, "the gate allows 1 to 160 characters"
    assert "\n" not in LINE, "one line only"
    assert LINE == LINE.strip() and "  " not in LINE, "no stray spacing"
    assert LINE.startswith("In 2030,"), "the prediction names its year"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
