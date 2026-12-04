"""Bitcoin Price Call: One Number, One Case.

Writes one 280-character-max forecast to /output/entry.txt.
Pure stdlib, deterministic: no network, no randomness, no input files.

Call: BTC $54,750 at 21:00 WIB (14:00 UTC), 5 December 2026.
Reasoning: the -11% flush to ~$52,450 is capitulation into the $50,000
psychological floor; oversold tape plus dip buyers should fuel a partial
rebound of ~+4.4%. Risk: if $50,000 breaks, $48,000 follows.
"""

import os

FORECAST = (
    "BTC $54,750 at 21:00 WIB, 5 Dec 2026. The -11% flush to ~$52,450 is "
    "capitulation into the $50,000 psychological floor; oversold tape plus "
    "dip buyers should fuel a partial rebound of ~+4.4%. If $50,000 breaks, "
    "$48,000 follows - but the bounce is the base case."
)


def verify() -> None:
    """Re-read the written file and confirm it holds the call and the hour."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert "$54,750" in text, "entry must name the $54,750 call"
    assert "21:00 WIB" in text, "entry must name the 21:00 WIB target hour"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    print(f"Verified /output/entry.txt: {len(text)} chars, call $54,750 present")


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
    verify()


if __name__ == "__main__":
    main()
