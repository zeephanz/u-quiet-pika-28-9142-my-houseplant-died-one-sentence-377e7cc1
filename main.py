import os

TEXT = "You left the cat a three-page care manual and me a sticky note saying 'water plant', so I took the hint and made my exit dramatic."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
