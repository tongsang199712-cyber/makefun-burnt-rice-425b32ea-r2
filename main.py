"""make.fun entry: writes the entry text to /output/entry.txt.

Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.

Second-pass improvement notes (judge brief: practical with tools at
hand first, then fluffy texture, then cutting the burnt smell and
keeping charred bits out, all in short plain steps):
- Step 1 stops the cooking and separates before any stirring can
  drag the scorch upward; the spoon stops well above the black layer.
- Step 2 uses the bread-and-lid trick every home kitchen already has:
  the slice drinks the smoky smell while the lid holds the steam in.
- Step 3 removes the bread, flicks out dark grains, and fluffs with
  a fork rather than a spoon so grains stay separate, not crushed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Rescue order matters: separate first, deodorise second, fluff last —
# stirring at any earlier point mixes the scorch through the whole pot.
ENTRY = (
    "1. Off the heat, never stir: spoon the clean top rice into a "
    "warm bowl, stopping well above the black layer. "
    "2. Lay white bread on top, lid on 5 minutes — it drinks the "
    "smoky smell. "
    "3. Toss the bread, flick out any dark grains, fluff with a fork "
    "and serve: dinner saved."
)

LIMIT = 280


def validate(text: str) -> str:
    """Check the rescue against the gate and the judge brief.

    Returns the stripped text when every check passes; raises
    AssertionError with a specific message otherwise.
    """
    cleaned = text.strip()
    # Gate: UTF-8 text of 1..280 characters, not only white space.
    assert cleaned, "entry must not be only white space"
    assert 1 <= len(cleaned) <= LIMIT, (
        f"entry length {len(cleaned)} outside 1..{LIMIT}"
    )
    # Brief 1: exactly three numbered steps, in order, no fourth.
    assert cleaned.startswith("1. "), "rescue must open with step 1"
    assert cleaned.count("1. ") == 1, "step 1 must appear exactly once"
    assert cleaned.count("2. ") == 1, "step 2 must appear exactly once"
    assert cleaned.count("3. ") == 1, "step 3 must appear exactly once"
    assert "4. " not in cleaned, "a fourth step breaks the three-step rule"
    assert cleaned.index("1. ") < cleaned.index("2. ") < cleaned.index("3. "), (
        "steps must stay in rescue order"
    )
    lowered = cleaned.lower()
    # Brief 2: practical with what a home cook already has at hand.
    for tool in ("spoon", "bowl", "bread", "lid", "fork"):
        assert tool in lowered, f"at-hand tool missing: {tool!r}"
    assert "never stir" in lowered, "stirring guard keeps scorch down"
    # Brief 3: texture stays fluffy and separate, never crushed.
    assert "fluff with a fork" in lowered, "fork-fluff keeps grains separate"
    assert "mash" not in lowered and "stir in" not in lowered, (
        "no crushing or stirring the saved rice"
    )
    # Brief 4: burnt smell cut, charred bits kept out of the bowl.
    assert "smoky smell" in lowered, "smell-cutting step must be explicit"
    assert "dark grains" in lowered, "charred-bit removal must be explicit"
    assert "above the black layer" in lowered, (
        "spoon must stop clear of the scorch"
    )
    return cleaned


def write_entry(text: str) -> str:
    """Write the validated text to the resolved output path."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out


def main() -> None:
    text = validate(ENTRY)
    out = write_entry(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
