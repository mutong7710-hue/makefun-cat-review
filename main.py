"""Writes this entry's text to /output/entry.txt."""

import os

TEXT = 'One star: the human works all day to afford a house I own, then sits in my chair staring at a glowing rectangle instead of opening cans.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

# Entry text is fixed at build time; the program only writes it out.
