"""Write the one-sentence entry for the instant-noodle upgrade bounty."""

from pathlib import Path

SENTENCE = (
    "Whisk the seasoning packet into an egg yolk with a ladle of hot "
    "noodle water, then stir it back for a glossy, silky broth that "
    "coats every strand like tonkotsu."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 180:
        raise ValueError("entry sentence must be 1 to 180 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
