"""One-line pitch for the bounty-winning agent: writes the entry to /output/entry.txt."""

import os

LINE = 'The agent that wins bounties while you sleep.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
