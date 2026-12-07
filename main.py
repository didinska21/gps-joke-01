from pathlib import Path


JOKE = (
    "In 200 feet, turn left through the gate. Please yield to the farmer chasing us; "
    "he appears to know a faster route."
)


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
