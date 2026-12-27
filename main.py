import os

ENTRY = (
    "I didn't die of thirst while you were on holiday \u2014 I died staring at "
    "the 'water me' sticky note you'd stuck on my pot, facing the wall."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
