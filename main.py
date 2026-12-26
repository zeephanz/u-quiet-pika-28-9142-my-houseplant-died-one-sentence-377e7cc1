import os
from pathlib import Path
ENTRY = 'Your neighbour watered the plastic plant beside me every day and told me to be more like it, so I obliged.'
LIMIT = 200
def validate(entry):
    assert entry == entry.strip()
    assert 1 <= len(entry) + 1 <= LIMIT
def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    validate(ENTRY)
    out.write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
