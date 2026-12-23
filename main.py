"""The one-line pitch: tagline for the bounty-winning agent, written to /output/entry.txt."""

from pathlib import Path

LINE = "The agent that wins bounties while you sleep."


def main() -> None:
    # The grader reads exactly this file after running the entrypoint.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
