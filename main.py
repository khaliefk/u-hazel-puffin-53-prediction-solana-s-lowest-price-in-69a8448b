"""Entry for make.fun competition u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why. The number is frozen
in this file; the program never touches the network.
"""

import os

ENTRY = "$55.18: lower highs from $62.94 to $60.64, the $58.63 shelf breaks and a sweep wick takes Dec 5 demand at $55.20 within 24h."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"length: {len(ENTRY)} characters, written to {out_path}")


if __name__ == "__main__":
    main()
