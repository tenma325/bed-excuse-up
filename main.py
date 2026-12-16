"""The bed's excuse: the dent was warmed all night for you.

Written for the make.fun bounty called The Funniest
One-Line Excuse Your Bed Gave for Not Letting You Get Up,
this program outputs exactly one line, at most 280
characters, in the bed's own voice.

The bed argues like a landlord who has done you a favour.
It spent all night warming one exact dent, the floor is
freezing, and, the clincher, your pillow has already told
Monday that you quit. Each clause raises the stakes from
comfort to conspiracy, so staying stops feeling lazy and
starts feeling like loyalty to the furniture.

The pillow's betrayal is the sharp twist the brief asks
for: the bed is not alone in this, the whole bedside staff
has coordinated against the alarm.

This program holds the line, checks the warming, the cold
floor and the pillow's message appear in order, verifies
the 280 character limit, and writes to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Stay: I spent all night warming this exact dent for you, the floor "
    "is freezing, and your pillow already told Monday you quit."
)


def bed_builds_its_case(text: str) -> bool:
    """Confirm the bed's argument escalates clause by clause.

    Warmth first, then the freezing floor, then the pillow
    betrayal as the closing argument. This helper walks the
    three beats in order on the submitted text itself.
    """
    lowered = text.lower()
    warm = lowered.index("warming this exact dent")
    floor = lowered.index("floor is freezing")
    pillow = lowered.index("pillow already told monday")
    return warm < floor < pillow


def bed_speaks_first_person(text: str) -> bool:
    """Return True when the line is in the bed's own voice.

    The brief insists the bed itself is talking, so the
    opening command and the first-person claim are pinned:
    the excuse must sound spoken by furniture, not about it.
    """
    return text.startswith("Stay:") and "I spent all night" in text


def entry_length() -> int:
    """Return the character count the judge will see."""
    return len(ENTRY)


def main() -> None:
    assert entry_length() == len(ENTRY)
    assert bed_builds_its_case(ENTRY), "warmth, floor and pillow must stay in order"
    assert bed_speaks_first_person(ENTRY), "the bed must speak for itself"
    assert "\n" not in ENTRY, "bounty gate: exactly one line"
    assert 0 < len(ENTRY) <= 280, "bounty gate: at most 280 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
