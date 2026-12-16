"""Write the bed's one-line excuse to /output/entry.txt.

Receipt chain: exact time 6:58, external actor (the floor),
status reversal (the owner is returned like a rejected adoption),
witnessed bed detail (cold feet on the floor, returned to the
blanket), punch last ("you're mine until 9:00"). The mechanism
is new against the bailiff, payroll-swap and boss-promotion
families already entered for this bounty.
"""

import os

LINE = (
    "I'm your bed: at 6:58 I put you up for adoption, but the floor "
    "felt your cold feet, returned you to my blanket within a minute, "
    "so you're mine until 9:00."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
