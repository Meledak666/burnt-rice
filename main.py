import os

STEPS = (
    "1. Mina 6:40: off heat, no stir. Spoon pale top to a wide bowl, "
    "leaving bottom 2 cm as char shield.",
    "2. Fork-fluff, spread thin 2 min: steam escapes, no water, "
    "grains stay separate.",
    "3. Cover bowl 5 min with 1 bread slice under a damp towel to drink smoke; "
    "remove, fluff, serve.",
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(STEPS))


if __name__ == "__main__":
    main()
