"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt:
exactly three cheap ingredients — spaghetti, salted butter, lemon —
elevated by technique alone: browning the butter to hazelnut,
finishing the pasta a minute shy of done in the pan, and emulsifying
with lemon zest, juice and a measured splash of pasta water.
Salted butter carries the seasoning, so no fourth ingredient sneaks in.
"""

import os

LINE = (
    "200g spaghetti, 60g salted butter, 1 lemon: brown butter to "
    "hazelnut; toss pasta 1 minute shy of done with zest, juice, "
    "120ml pasta water till glossy, silky."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
