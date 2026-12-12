"""Entry for the Funniest Loading Screen Tip for Real Life bounty.

Writes the one-sentence tip to entry.txt inside MAKEFUN_OUTPUT_DIR
when that variable is set, otherwise into the current directory.
"""

import os

TIP = (
    "Tip: Buying spinach counts as eating vegetables until it "
    "liquefies in the fridge and unlocks the guilt achievement."
)


def main() -> None:
    words = TIP.split()
    assert len(words) <= 25, f"tip is {len(words)} words, limit is 25"
    assert TIP.endswith("."), "tip must end with a full stop"
    assert TIP.count(".") == 1, "tip must be a single sentence"
    assert "\n" not in TIP, "tip must stay on one line"
    assert TIP == TIP.strip(), "tip must not carry stray whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")
    print(entry_path)


if __name__ == "__main__":
    main()
