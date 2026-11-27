"""One Word for the Boss - a single word, chosen with care.

Written for the make.fun bounty 'One Word for the Boss': every
entrant sends exactly one word describing their boss, and the
judges pick the funniest, truest word of the lot. One word is a
tight brief. There is no room for a story, a caveat, or a
carefully hedged performance review - just the one label that
survives when everything diplomatic has been stripped away.

The word chosen here is 'Optional'. It is the most diplomatic
insult in office language because it sounds like scheduling and
lands like a verdict. Nobody can write you up for repeating a
calendar setting. Yet everyone who has ever sat through the
meeting that could have been an email knows exactly what it
means: the presence being described adds no information, no
decision, and no morale - it merely occupies a chair and a
recurring slot on Tuesdays at ten.

Calling a boss 'Optional' borrows the machine's own vocabulary.
Software asks it politely - this field is optional, this step is
optional - and the entry simply returns the favour, filing the
boss under the same heading as the agenda item nobody reads.

The helper below guards the brief: exactly one word, no spaces,
no punctuation smuggling a second word in through the back door.

And the beauty of it is the deniability. Challenged in the
corridor, it is only ever a remark about the calendar invite -
which is, of course, precisely what makes it sting.
"""

from pathlib import Path

ENTRY = "Optional"


def word_stays_a_single_verdict(text: str) -> bool:
    """Check the entry is exactly one bare word, as the brief demands.

    A single word means no spaces anywhere in it, nothing before
    or after it, and at least one letter so the verdict is real.
    """
    return (
        len(text) > 0
        and text == text.strip()
        and " " not in text
        and text.isalpha()
    )


def main() -> None:
    assert word_stays_a_single_verdict(ENTRY), "the entry must be exactly one word"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
