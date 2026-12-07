from pathlib import Path


JOKE = (
    "Continue straight through the cornfield. Please ignore the farmer waving both arms; "
    "returning to the road would add three minutes."
)


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
