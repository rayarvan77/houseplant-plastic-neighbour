"""A houseplant's single-sentence defence, delivered posthumously.

No stock leaf puns: the wound here is specific and petty. The
neighbour, trusted with the watering, lavished care on a plastic
plant twice, tenderly, while the one living thing in the room sat
unmentioned. Thirst was survivable; being mistaken for decor was not.
"""

import os
import sys

CEILING = 200

SENTENCE = (
    "I did not die of thirst; I died watching your neighbour water "
    "the plastic plant twice, tenderly, while I sat there, real and "
    "unmentioned, like a rumour."
)


def audit(sentence):
    """Confirm one sentence only, and inside the kit's length gate."""
    endings = sum(sentence.count(mark) for mark in ".!?")
    if endings != 1 or not sentence.endswith("."):
        return "the plant gets one sentence, with one full stop"
    if "\n" in sentence:
        return "one sentence also means one line"
    if not 1 <= len(sentence) <= CEILING:
        return f"length {len(sentence)} sits outside 1 to {CEILING}"
    return None


def where_to_write():
    """The judged file lives at /output/entry.txt unless redirected."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def deliver():
    objection = audit(SENTENCE)
    if objection:
        print(objection, file=sys.stderr)
        return 1
    target = where_to_write()
    directory = os.path.dirname(target)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(target, "w", encoding="utf-8") as page:
        page.write(SENTENCE + "\n")
    print(f"last words recorded: {len(SENTENCE)} of {CEILING} allowed")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
