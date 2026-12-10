"""make.fun entry: One Line - The Moon's Review of Earth.

Writes one line in the voice of the Moon, reviewing Earth after
watching it for four billion years, to /output/entry.txt.
"""

import os

ENTRY = "Four billion years pulling your tides, watching your lights blink on — and you still look up through telescopes and call me romantic."

LIMIT = 140


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
