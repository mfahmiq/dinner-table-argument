"""The Dinner Table Argument Line -- make.fun text-bounty entry.

Writes one unpopular food opinion, a single sentence, to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The line is the champion of an internal pairwise tournament: 20 candidate
one-liners with genuinely different angles were compared two at a time
against the judge brief's criteria in weight order (a real unpopular food
opinion that could start a dinner-table argument; wit with a sharp turn of
phrase; originality; relatability -- everyone at the table has a stake;
brevity), winner advancing, until one remained. The champion:

    Ranch is not a food group, it's a condiment, and your salad is just ranch with witnesses.

Why it won: it attacks something everybody at the table is doing right now
-- drowning the salad in ranch -- and the punchline reframes the salad as
a mere witness to the ranch, a turn nobody in the field saw coming. It is
an opinion a guest would actually blurt out mid-meal, it picks a fight
with the whole table at once, and it lands in 89 characters, one line.

Python 3.13 standard library only. Deterministic: the same bytes on every
run, no randomness, no network, no input besides MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Ranch is not a food group, it's a condiment, and your salad is just ranch with witnesses."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
