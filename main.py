"""One-liner entry: Placard from 3026.

Why it fits the judge brief: deadpan museum-wall-card voice, single sentence, specific object (coiled white charging cable) with concrete particulars, never winks. Revised: the eleven-month replacement ritual is the exhibit — the cable is ordinary, the ritual is the joke.
"""
import os

LINE = 'Exhibit 47: a coiled white cable, circa 2026, used daily to transfer power into a handheld glass slab and ritually replaced every eleven months when it stopped working for reasons no one recorded.'

assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside gate 1..280"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
