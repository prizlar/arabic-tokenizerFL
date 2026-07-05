import random
import re

IN = "data/corpus.txt"
ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")

with open(IN, encoding="utf-8") as f:
    lines = [line.rstrip("\n") for line in f]

total_chars = sum(len(l) for l in lines)
total_words = sum(len(l.split()) for l in lines)
arabic_chars = sum(len(ARABIC.findall(l)) for l in lines)

print("=== STATS ===")
print(f"articles:          {len(lines):,}")
print(f"total words:       {total_words:,}")
print(f"total characters:  {total_chars:,}")
print(f"Arabic characters: {100 * arabic_chars / total_chars:.1f}% of all characters")
print()

print("=== 15 RANDOM SAMPLES ===")
for l in random.sample(lines, 15):
    print("-", l[:250], "..." if len(l) > 250 else "")
    print()