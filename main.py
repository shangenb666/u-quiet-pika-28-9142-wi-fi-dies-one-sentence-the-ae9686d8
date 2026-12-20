"""Entry for the make.fun bounty: Wi-Fi dies, one funny backup plan.

One sentence with no links, no names, no personal details and no
file references (the kit caps the text at 240 characters). The plan
is candles, a dusty card deck and the router manual read aloud like
scripture, and it lands on an already-happened fact: by 10:15 three
people had already sworn they never agreed to that rule. The
sentence is 221 characters, inside the 240-character cap.
"""

ENTRY = (
    "When the Wi-Fi dies at 9:47 p.m., our backup plan is candles, "
    "the dusty card deck, and reading the router manual aloud like "
    "scripture by candlelight — by 10:15 three people had already "
    "sworn 'I never agreed to that rule.'"
)


def main() -> None:
    """Write the entry line to the output files and echo it."""
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
