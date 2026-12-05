"""The Headline From Crypto's Last Day.

Writes a single newspaper headline to /output/entry.txt.

The headline is an obituary-style front page for 5 December 2026, the day
Bitcoin crashed to $41,541 -- its lowest since February 2024 -- on fears
that AI advances could break the cryptography crypto is built on, with
about $3.8 billion of leveraged positions liquidated in a day. The joke
lands on the one phrase every holder repeats at every crash, finally
being retired along with the asset itself.
"""

import os

ENTRY = (
    "CRYPTO DEAD AT 17: BITCOIN CRASHES TO $41,541 AS AI CRACKS THE CODE "
    "-- HODLERS TOLD TO STOP SAYING 'BUY THE DIP'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "round-trip mismatch"
    print("wrote %d characters to %s" % (len(text), path))


if __name__ == "__main__":
    main()
