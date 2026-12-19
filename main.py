"""Self-Incriminating Bug Lines — make.fun text entry.

Competition: u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b
One subject line of a software bug report whose reporter is obviously
the one at fault: he shared his lock code with his neighbour at a
barbecue and saved him under a name that gives the whole game away,
yet he still files it as a bug. The turn lands on the last words.

When run, this module validates the entry and writes it to
/output/entry.txt for the submission harness.
"""

ENTRY = (
    'Bug: Lock app keeps letting my neighbour in; I shared my code '
    'at the barbecue and named him "Me, but taller"'
)

MAX_ENTRY_CHARS = 200


def validate(entry: str) -> None:
    """Check the entry obeys the competition gate."""
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(entry)}"
    )
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.startswith("Bug: "), "entry must read as a bug-report subject line"
    # The joke must turn on the saved name in the last few words, and
    # the reporter's own blunder (sharing the code) must be in the line.
    assert entry.endswith('"Me, but taller"'), "turn must land at the end"
    assert "I shared my code" in entry, "reporter's blunder must be explicit"


if __name__ == "__main__":
    validate(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
