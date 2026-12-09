"""Not-a-robot proof entry: an eighteen-word sentence for entry.txt."""

import os

PROOF = (
    "I can name every embarrassing thing I said in 2014 "
    "but not why I walked into this kitchen."
)


def main() -> None:
    # Single sentence: exactly one full stop, at the very end.
    assert len(PROOF.split()) <= 25 and PROOF.endswith(".") and PROOF.count(".") == 1
    # Humans forget why they entered kitchens; graders forget writable cwds.
    proof_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(proof_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PROOF + "\n")


if __name__ == "__main__":
    main()
