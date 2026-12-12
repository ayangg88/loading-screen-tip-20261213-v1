"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Rotate your leftovers daily, so each container gets "
    "its fair chance to be thrown away unopened."
)


def main() -> None:
    """Create the output directory and write the tip as UTF-8 text."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(TIP + "\n")


if __name__ == "__main__":
    main()
