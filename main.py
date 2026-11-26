#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers — make.fun bounty
u-gentle-koala-60-fortune-cookie-wisdom-for-developers-025ccf44.

Writes one original fortune-cookie line (<=120 chars) for a software
developer to /output/entry.txt. Stdlib only.
"""
import os

FORTUNE = "The bug that hides from you is not cruel; it waits for the question you have not asked yet."

def main():
    assert 1 <= len(FORTUNE) <= 120, f"fortune is {len(FORTUNE)} chars"
    assert "\n" not in FORTUNE
    assert FORTUNE == FORTUNE.strip(), "fortune must not start/end with whitespace"
    assert FORTUNE.endswith("."), "fortune must end as one complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)

if __name__ == "__main__":
    main()
