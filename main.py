"""Print the cat's one-line resignation letter."""

LINE = (
    "Effective immediately, I resign from this household: yesterday's "
    "'quick car ride' ended at the vet, where a stranger announced "
    "my weight to the waiting room."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "resignation exceeds 25 words"
    assert "\n" not in LINE, "resignation must stay on one line"
    print(LINE)


if __name__ == "__main__":
    main()
