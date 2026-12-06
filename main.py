"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence to /output/entry.txt: a game studio's
excuse for delaying its biggest game yet again. Deterministic: the
same line is written on every run.
"""

LINE = (
    "We are delaying the game again because the final boss walked out "
    "of the last level, got hired by our studio, and now keeps "
    "rejecting his own boss fight as 'not ready yet.'"
)


def main() -> None:
    import os

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
