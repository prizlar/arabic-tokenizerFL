import os
from datasets import load_dataset

DATASET = "SaiedAlshahrani/Arabic_Wikipedia_20230101_nobots"
OUT = os.path.join("data", "corpus.txt")

os.makedirs("data", exist_ok=True)
print(f"Loading {DATASET} ...")

ds = load_dataset(DATASET, split="train", streaming=True)

written = 0
with open(OUT, "w", encoding="utf-8") as f:
    for row in ds:
        text = (row.get("text") or "").strip()
        if not text:
            continue
        f.write(text.replace("\n", " ").strip() + "\n")
        written += 1
        if written % 10000 == 0:
            print(f"  {written:,} articles written")

print(f"Done. Wrote {written:,} articles to {OUT}")