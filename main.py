"""Write the tiny holiday to /output/entry.txt.

Mechanism: a receipt chain with an external actor. The fare and
the exact boarding time are the receipts, the driver is the second
party, and the status reversal is that the passenger throws the
party while the driver gains naming power over the passenger's
own stop, a place the passenger thought was already settled. Criterion order: the holiday name and its celebration
arrive in one line first, then charm (a quiet verse for a stranger
who drives everyone), then originality (an unofficial birthday
nobody declared), then a ritual anyone can do today for one fare,
with no filler after the punch: the renamed stop is the last
thing read.
"""
import os

LINE = (
    "Unofficial Bus Driver's Birthday: pay the $2 fare at 6:06, "
    "sing one quiet verse, and let the driver rename your stop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
