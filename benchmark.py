import glob
from tokenizers import Tokenizer

TEST = "data/test.txt"

with open(TEST, encoding="utf-8") as f:
    lines = [l for l in f.read().split("\n") if l]

words = sum(len(l.split()) for l in lines)
chars = sum(len(l) for l in lines)

print(f"test set: {words:,} words, {chars:,} characters\n")

results = []
for path in sorted(glob.glob("tokenizer_*.json")):
    tok = Tokenizer.from_file(path)
    total_tokens = sum(len(tok.encode(l).ids) for l in lines)
    tokens_per_word = total_tokens / words
    chars_per_token = chars / total_tokens
    results.append((path, total_tokens, tokens_per_word, chars_per_token))

results.sort(key=lambda r: r[2])  # best (lowest tokens/word) first

print(f"{'tokenizer':<22}{'tokens':>12}{'tokens/word':>14}{'chars/token':>14}")
print("-" * 62)
for name, tokens, tpw, cpt in results:
    print(f"{name:<22}{tokens:>12,}{tpw:>14.3f}{cpt:>14.2f}")