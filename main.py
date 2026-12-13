"""One-line Yelp review from a wallet about its owner's spending.

Entry for the make.fun bounty "Your Wallet's One-Line Yelp Review
of Your Spending". Prints the line and writes it to
/output/entry.txt when that directory is writable.
"""

import os

ENTRY = (
    "★★☆☆☆ Buys 'essentials' at 2 a.m., tips like a billionaire, "
    "then glares at my balance like I personally betrayed him. "
    "I'm leather, not his financial advisor."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
