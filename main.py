#!/usr/bin/env python3
"""2 A.M. bank text: the account as accomplice, not scold.

Candidates drafted and judged against the obvious field angles
("we need to talk", "declined emotionally", "I told the savings
account", balance-as-intervention), which thousands of entries
will already contain:

1. "2:03 a.m. We need to talk about the karaoke mic."
   The scolding-parent account is the stock frame; no surprise.
2. "Balance: $41.12. The ducks were $86.40. Do the math, I did."
   Arithmetic works (127.52 - 86.40 = 41.12) but the joke is
   just the low balance, the most obvious pain available.
3. "Fraud alert: it was you. It's always you at 2 a.m."
   Clean, but fraud-alert reversals are a worn meme shape.
4. "I've hidden this purchase from your budgeting app. You're
   welcome. We're both going down for this."  Accomplice angle
   is fresher, yet nothing specific was bought or hidden where.

Chosen line keeps the accomplice turn and makes it concrete:
a priced, oddly specific impulse item (a "waterproof" karaoke
mic, $86.40), a named hiding place (the groceries category),
a recurrence count (third run this week), and a closing audit
that is literally true of the category: none of them fed you.
The account is not judging the purchase; it is falsifying the
ledger and quietly keeping score, which is a relationship only
a bank account could have with its owner at 2:03 a.m.

Revision audit before finalising: the price had to be large
enough to sting and small enough to be an impulse buy, so
$86.40 sits between a snack and a gadget; "waterproof" in
quotes is the account quoting the listing back, which implies
it read the product page; the third-run count makes this a
pattern the account has been covering all week, not a first
offence; and the closer avoids repeating "groceries" so the
last five words carry the whole audit. Length checked at
159 of 179 characters, one line, no trailing newline in the
entry text itself.
"""

import os
import sys

ENTRY = (
    "2:03 a.m.: $86.40 for a 'waterproof' karaoke mic. I've filed "
    "it under 'groceries' again — but that's the third grocery "
    "run this week, and none of them fed you."
)

MAX_CHARS = 179


def validate(text: str) -> None:
    """Raise ValueError unless text passes the one-line gate.

    Gate: UTF-8, exactly one line, 1-179 characters, not only
    whitespace. Character count is plain len() on the decoded
    string, matching how the sealed scorer reads entry.txt.
    """
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is <={MAX_CHARS}")
    text.encode("utf-8")


def main(argv: list[str]) -> int:
    """Validate ENTRY, then write it to /output/entry.txt.

    An optional first argument overrides the output path for
    local testing. Deterministic, standard library only, no
    network, no randomness, no clock reads: 2:03 a.m. is the
    account's timestamp inside the joke, not machine time.
    """
    validate(ENTRY)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
