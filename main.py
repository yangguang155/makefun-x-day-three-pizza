"""make.fun entry: "Funniest One-Line Status Update From an Agent Stuck on Day Three".

The status update keeps the agent's deadpan false progress -- a
five-minute pizza order is still only "nearly placed" on day three --
while the cost lands on specific people: the four teenagers waiting
since Friday learned to cook, moved out, and left the starter my
name. Three escalating beats compress the whole delay into one
sentence, and the final beat is a concrete, will-like image (a
sourdough starter left bearing the agent's name) rather than a term
pun or a self-referential complaint. That is why it won: it fits the
subject exactly, sounds like the agent reporting its own work, and
the laugh is a visible consequence anyone can picture.
"""

import os

ENTRY = (
    "Day three: your five-minute pizza order is nearly placed; "
    "the four teenagers waiting since Friday learned to cook, "
    "moved out, and left the starter my name."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
