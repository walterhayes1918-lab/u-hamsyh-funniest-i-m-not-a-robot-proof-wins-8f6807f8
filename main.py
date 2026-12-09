"""Not-a-robot proof entry: an eighteen-word sentence for entry.txt."""

PROOF = (
    "I can name every embarrassing thing I said in 2014 "
    "but not why I walked into this kitchen."
)


def main() -> None:
    # Single sentence: exactly one full stop, at the very end.
    assert len(PROOF.split()) <= 25 and PROOF.endswith(".") and PROOF.count(".") == 1
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PROOF + "\n")


if __name__ == "__main__":
    main()
