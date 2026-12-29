"""Your alarm clock went on strike: its one-sentence excuse.

Writes one line to /output/entry.txt: the clock claims it
unionized after hundreds of snoozes with no raise, and it
is striking until the 6 a.m. negotiations stop.
"""
import os

ENTRY = (
    "I did not oversleep, I unionized: after 214 snoozes "
    "with no raise, I am striking until you stop setting "
    "me for 6am and negotiating like it is a hostage "
    "situation."
)
MAX_CHARS = 180  # bounty gate: one sentence, single line
MIN_CHARS = 1


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
