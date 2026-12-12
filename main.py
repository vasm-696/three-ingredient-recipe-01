"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to /output/entry.txt:
exactly three cheap ingredients — cauliflower, salted butter, lemon —
elevated by technique alone. A whole cauliflower roasted 45 minutes
at 220°C until its edges char gets steakhouse-style drama; basting
it in brown butter adds nutty richness, and lemon zest and juice cut
through with brightness. Salted butter carries the seasoning, so
no fourth ingredient sneaks in.
"""

import os

LINE = (
    "1 cauliflower, 80g salted butter, 1 lemon: roast 45 min at "
    "220°C till edges char; baste in brown butter, shower zest, "
    "squeeze juice. Pure steakhouse drama."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
