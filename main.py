"""Microwave's Best Excuse entry: one line, 68 bytes.

The microwave commits the wrong act and reports it deadpan as a
success: it heated the plate instead of the food, and still served
it right on time. One sentence, one mechanism, appliance's own
voice, landing fact — never a shrug.
"""

import os

ENTRY = "I heated the plate, not the food, and still served it right on time."

def main():
    # The gate accepts 1–280 characters, one line, not only whitespace.
    if not (1 <= len(ENTRY) <= 280) or "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry fails the gate: must be 1-280 chars, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
