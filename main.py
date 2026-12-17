"""The Funniest 2030 Prediction in One Line (v2, finisher pass).

One wholesome, believable prediction, at most 160 characters:
a family-chat AI summarizes 412 messages into Sunday dinner,
Dad's lost glasses, and the question nobody answered Mom on.

Finisher re-read (second editing pass, fresh session): the line
was read aloud against two tightened variants -- dropping "our"
and swapping "summarize" for "condense". Both lost: "our" makes
the chat the reader's own family in one word, and "summarize" is
the exact verb chat apps already use, so it reads as a headline
from 2030 rather than a joke about one. The 412 count, the three
quoted beats, and "nobody answered Mom" landing last all stay.
"""

from pathlib import Path

LINE = (
    "In 2030, our family-chat AI will summarize 412 messages: "
    '"Dinner Sunday, Dad\'s glasses are lost, and nobody '
    'answered Mom."'
)
OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    assert 1 <= len(LINE) <= 160, "the gate allows 1 to 160 characters"
    assert "\n" not in LINE, "one line only"
    assert LINE == LINE.strip() and "  " not in LINE, "no stray spacing"
    assert LINE.startswith("In 2030,"), "the prediction names its year"
    assert LINE.endswith('answered Mom."'), "punchline lands last"
    assert len(LINE) == 122, "finisher pass froze the line at 122 chars"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
