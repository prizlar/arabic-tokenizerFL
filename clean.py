import os
import re
import random

IN = "data/corpus.txt"
TRAIN = "data/train.txt"
TEST = "data/test.txt"

ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")

MIN_WORDS = 3
MIN_ARABIC_RATIO = 0.5
TEST_FRACTION = 0.01

def arabic_ratio(line):
    no_space = line.replace(" ", "")
    if not no_space:
        return 0.0
    return len(ARABIC.findall(line)) / len(no_space)

seen = set()
kept = []
dropped = 0

with open(IN, encoding="utf-8") as f:
    for line in f:
        line = re.sub(r"\s+", " ", line.strip())
        if len(line.split()) < MIN_WORDS:
            dropped += 1
            continue
        if arabic_ratio(line) < MIN_ARABIC_RATIO:
            dropped += 1
            continue
        if line in seen:
            dropped += 1
            continue
        seen.add(line)
        kept.append(line)

random.seed(42)
random.shuffle(kept)
n_test = max(1, int(len(kept) * TEST_FRACTION))
test, train = kept[:n_test], kept[n_test:]

with open(TRAIN, "w", encoding="utf-8") as f:
    f.write("\n".join(train) + "\n")
with open(TEST, "w", encoding="utf-8") as f:
    f.write("\n".join(test) + "\n")

print(f"kept {len(kept):,} lines, dropped {dropped:,}")
print(f"train: {len(train):,} lines -> {TRAIN}")
print(f"test:  {len(test):,} lines -> {TEST}")