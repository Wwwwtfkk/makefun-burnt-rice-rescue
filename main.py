"""Save the Burnt Rice: three steps to /output/entry.txt."""
import os

# Exactly three steps: rest, lift the pale top, steam off the smoke.
TEXT = """1. Off the heat, lid on: rest 5 minutes; never stir or scrape the bottom.
2. Spoon only the pale top layer into a clean warm bowl, leaving every dark grain behind.
3. Cover with a damp cloth 2 minutes, fluff gently — steam lifts the smoke, grains stay separate."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
