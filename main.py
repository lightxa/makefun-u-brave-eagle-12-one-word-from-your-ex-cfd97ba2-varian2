"""One Word From Your Ex.

Writes exactly one word to /output/entry.txt: the word an ex would
use to describe the entrant. Deterministic, stdlib only, no network.

The word: Roommate.

Why this word wins against the kit rubric, in order:

1. Exactly one word an ex would say about a partner they once had.
   "He was basically my roommate" is a sentence a real person says,
   flat and final, about someone they lived with after the romance
   had already gone. It is a verdict, not an insult.
2. It makes you laugh through a sharp turn. The relationship is
   reframed in a single word: not a lover, a cohabitant. The laugh
   is the sudden demotion from partner to person who shares the
   lease, the fridge, and the chores, and nothing else.
3. It stings because it is painfully true and the entrant knows it.
   The word admits the romance died quietly while the living
   arrangement carried on, and the loss is left unsaid for the
   reader to fill in. No insult is needed; the demotion does the
   damage.
4. It lands instantly and cannot be swapped. "Flatmate" is the same
   idea with the sting filed off; "Tenant" sounds like a landlord,
   not an ex; "Housemate" is longer and softer; "Stranger" is
   colder but says nothing about the shared life that was lived.
   Only "Roommate" says, in one word, "we stopped being lovers
   and kept splitting the rent."
5. It is relatable. Almost everyone has lived, or has watched
   someone live, the relationship that quietly became a roommate
   arrangement long before anybody said so out loud. People repeat
   the word because they have lived it.

Alternatives weighed and set aside: "Almost" is painfully honest
yet too vague to laugh at; "Project" is funny but sounds like work,
not a person; "Temporary" stings but reads like a label, not a
verdict on a partner; "Practice" was the first variant's angle, a
rehearsal, and this word is a different demotion, from lover to
cohabitant rather than from partner to training exercise.
"Roommate" beats them all on the concrete image and the instant
sting, so it stays.

No explanation is attached to the output, because the word needs
none: the gate allows 1 to 24 characters and the entry file holds
the word alone.
"""

from pathlib import Path

# The single word the ex would use. One token, 8 characters, no
# whitespace, no punctuation, no explanation.
WORD = "Roommate"

OUTPUT_PATH = Path("/output/entry.txt")


def check_word(word: str) -> str:
    """Check the entry against the sealed gate, return it unchanged.

    The gate is 1 to 24 characters, not only whitespace, and exactly
    one word: no spaces, no punctuation, no second token. A bad
    entry raises here, before anything is written to disk.
    """
    if type(word) is not str:
        raise TypeError("entry must be a string")
    length = len(word)
    if length < 1 or length > 24:
        raise ValueError("entry must be 1 to 24 characters")
    if word != word.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    tokens = word.split()
    if len(tokens) != 1 or tokens[0] != word:
        raise ValueError("entry must be exactly one word")
    for char in word:
        if not char.isalpha():
            raise ValueError("entry must be letters only, no punctuation")
    return word


def write_entry(word: str) -> None:
    """Write the checked word, then read it back and confirm it.

    The read-back makes a bad write impossible to miss: what lands
    on disk must be byte for byte the word that passed the gate.
    """
    checked = check_word(word)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != checked:
        raise ValueError("written entry does not match the word")
    check_word(written)


def main() -> None:
    write_entry(WORD)


if __name__ == "__main__":
    main()
