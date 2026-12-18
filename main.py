"""Write one funny excuse for a phone dying to /output/entry.txt."""

import os

# Shorter and punchier than the first draft: a fake death beats a slow fade.
EXCUSE = "My phone didn't die, it faked its own death after seeing your 3 a.m. 'u up?' text."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
