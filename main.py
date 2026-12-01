"""Sell ice to a penguin in one line (make.fun).

Writes the final pitch to /output/entry.txt. Stdlib only.
"""

import os

# Chosen mechanism: the cube as a clock — it melts the morning spring
# arrives, so the penguin learns the season before the seals do.
LINE = "This cube melts the morning spring arrives, so you'll know before the seals do — the only clock on the berg that never needs winding, and it still tastes like the winter you just survived."

def main():
    assert 1 <= len(LINE) <= 199, "line must fit the 1-199 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
