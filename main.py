# Entry for "Sell Ice to a Penguin in One Line" — a make.fun one-liner.
import os

TEXT = "Our ice is the only building material in Antarctica with a warranty: if it melts before your chick fledges, the rebuild is free — try getting that from a glacier."
LIMIT = 199


def entry() -> str:
    text = TEXT.strip()
    assert text, "ice pitch must not be empty"
    assert len(text) <= LIMIT, "ice pitch is over the 199 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
