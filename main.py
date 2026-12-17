"""make.fun entry: writes the entry text to /output/entry.txt.

Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = '1. Off the heat, do not stir: spoon the top two-thirds into a warm bowl, stopping 1 cm above the scorch. 2. Lay a slice of white bread on the rice, cover 5 minutes to soak up smoke. 3. Lift the bread out, pick out dark grains, fluff gently with a fork.'

LIMIT = 280


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    assert text.count("1. ")==1 and text.count("2. ")==1 and text.count("3. ")==1, "exactly three numbered steps"
    assert "4. " not in text
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            out = "/output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            os.makedirs("output", exist_ok=True)
            out = "output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
