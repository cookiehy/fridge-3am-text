"""Write the fridge's 3 a.m. text message to /output/entry.txt."""

import os

TEXT = (
    "3:07am. You opened me, stared at the leftover rice like it owed "
    "you money, took nothing. I'm a fridge, not a nightlight with snacks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
