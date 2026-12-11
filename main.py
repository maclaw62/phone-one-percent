"""The moment a phone dies at 1% battery: the last bar, the bargaining
with the charger, the goodbye text typed one letter per second. One
funny line, in one breath.
"""

import os

LINE = (
    "At 1%, my phone went into hospice: it dimmed the screen, whispered "
    "goodbye, and died mid-sentence while I was still typing "
    "'almost home'."
)


def last_percent() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one funny line, 137 characters, about 1% battery


if __name__ == "__main__":
    last_percent()
