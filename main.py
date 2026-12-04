"""Office Joke-Off entry.

Writes one original one-sentence joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The joke must be exactly one sentence, under 200 characters, and
original: no printer, no Monday meeting, no "per my last email",
no broken coffee machine.
"""

import os

JOKE = (
    "The office plant has survived three managers, two restructures "
    "and one office move, so HR has started asking it to mentor the "
    "new starters."
)


def main() -> None:
    # Gate guard: one sentence, one full stop at the end, under 200 chars.
    assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
