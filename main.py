"""Entry: save the burnt rice, three-step kitchen rescue.

Exactly three short steps in English, written to entry.txt.
Practical first: lift the clean top layer without scraping,
steam the smoke out with bread, then fluff so the texture
stays separate instead of turning mushy.
"""
import os

# Revised: exactly three steps, no scraping, bread trick kept.
TEXT = (
    "1. Scoop only the pale top layer into a clean bowl, "
    "leaving every browned grain behind; never scrape the bottom.\n"
    "2. Lay a slice of plain bread on the hot rice, cover 5 "
    "minutes, then discard the bread; it pulls out the burnt smell.\n"
    "3. Fluff gently with a fork, add a teaspoon of butter or "
    "sesame oil, and serve at once so the grains stay separate."
)


def check_steps(text):
    # Three moves only: lift clean rice, let bread drink
    # the smoke, fluff before the grains stick together.
    lines = text.strip().splitlines()
    assert lines[0].startswith("1.")
    assert "bread" in lines[1]
    assert lines[2].startswith("3.")
    return text


def main():
    check_steps(TEXT)
    assert len(TEXT.strip().splitlines()) == 3, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
