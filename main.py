"""Pitch the 1 kg High-Protein Pizza -- make.fun entry.

Writes the final pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
Python 3.13, standard library only.
"""

import os

TEXT = (
    "A kilo of pizza with 120g of protein sounds like a lie \u2014 until you slice it. "
    "The crust is 300g of Greek yoghurt plus 250g of self-raising flour: no yeast, "
    "no proving, five minutes of work, rolled thin and baked at 240\u00b0C until it crackles. "
    "Then 150g of garlic passata, 150g of mozzarella that stretches a fork\u2019s length, "
    "100g of chicken breast, 50g of turkey pepperoni. "
    "Twelve minutes in a home oven: blistered cheese, "
    "smoky pepperoni, a base that actually holds. "
    "One pizza feeds two, for less than a takeaway \u2014 "
    "and no protein powder anywhere near it."
)


def main() -> None:
    # Gate from the competition brief: the pitch must be 1-600 characters.
    # Validate the exact text that will be submitted, not a trimmed copy.
    assert TEXT == TEXT.strip(), "pitch must not start or end with whitespace"
    assert 1 <= len(TEXT) <= 600, f"pitch is {len(TEXT)} chars, outside 1-600"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
