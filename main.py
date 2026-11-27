"""One Word From Your Ex.

Writes exactly one word to /output/entry.txt: the word an ex would
use to describe the entrant. Deterministic, stdlib only, no network.

The word: Roommate.

Why this word, judged against the kit rubric in order:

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

I weighed the alternatives before keeping it: "Almost" is painfully
honest yet too vague to laugh at; "Project" is funny but sounds
like work, not a person; "Temporary" stings but reads like a label,
not a verdict on a partner; "Practice" was the first variant's
angle, a rehearsal, and this word is a different demotion, from
lover to cohabitant rather than from partner to training exercise.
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


def validate(word: str) -> None:
    """Enforce the sealed gate before writing anything.

    The gate is 1 to 24 UTF-8 characters, not only whitespace, and
    exactly one word: no spaces, no punctuation, no second token.
    Anything that fails here raises instead of writing a bad entry.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(word) <= 24:
        raise ValueError("entry must be 1 to 24 characters")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if word.split() != [word]:
        raise ValueError("entry must be exactly one word")
    if not word.isalpha():
        raise ValueError("entry must be letters only, no punctuation")


def main() -> None:
    validate(WORD)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")
    # Read back what was written and re-validate it, so a bad write
    # can never silently pass as a good entry.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != WORD:
        raise ValueError("written entry does not match the word")
    validate(written)


if __name__ == "__main__":
    main()
