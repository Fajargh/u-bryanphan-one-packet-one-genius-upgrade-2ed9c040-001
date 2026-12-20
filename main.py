"""One Packet, One Genius Upgrade — a single-sentence make.fun entry.

The upgrade: an egg-yolk and Kewpie-mayo emulsion, tempered with hot
broth, which turns thin instant-noodle soup into a silky, rich broth.
"""

import os

ENTRY = (
    "Whisk an egg yolk with a spoon of Kewpie mayo, temper it with "
    "steaming broth and stir it back: thin soup turns silky, tangy "
    "and tonkotsu-rich, coating every springy noodle."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
