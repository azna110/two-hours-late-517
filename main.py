"""Two Hours Late, One Perfect Excuse — entry for make.fun.

Writes one short, deterministic excuse text to /output/entry.txt.
No randomness, no clock, no network: the same message every run.
"""

import os

MESSAGE = (
    "Sorry boss, my alarm rang inside my dream, so I joined the meeting "
    "there and woke when it ended—two hours late. Running in now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
