"""Taste of Home: One Line, One Trick.

Judge order (from RULES.txt): dish + one trick first, then
mouth-watering read, humour that grows out of the cooking, one
concrete doable trick, and a natural at-the-table voice.
Gate: UTF-8 text, 1-200 characters, not only whitespace.

Polish notes vs the lasagne draft: the roast-potato line wins on
the judge's first weighted criteria -- hissing fat and shattering
golden edges read more mouth-watering than set cheese layers,
"Dad tests six" is a family laugh that grows out of the cooking,
and the single trick (shake them rough after a timed parboil,
with the roast temperature) is more specific and doable than a
plain rest.
"""

import os

ENTRY = (
    "Grandma's roast potatoes: shake them rough after an 8-minute "
    "parboil, roast in hissing goose fat at 220°C until craggy "
    "edges turn golden and shatter — Dad 'tests' six before "
    "they reach the table."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate checks: 1-200 UTF-8 characters, not only whitespace,
    # one line naming a dish and a single concrete trick.
    assert 1 <= len(text) <= 200, len(text)
    assert text and not text.isspace()
    assert "\n" not in text
    assert "roast potatoes" in text  # named dish
    assert "shake them rough" in text  # the one trick
    assert "8-minute" in text and "220°C" in text  # specificity
    text.encode("utf-8")  # must be UTF-8 encodable
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/200")


if __name__ == "__main__":
    main()
