"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line to /output/entry.txt.
Pure standard library only. No network, no randomness, no file reads.
"""

import os

ENTRY = "My router has one job and it does it like an intern on their last day."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
