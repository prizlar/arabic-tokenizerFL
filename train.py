from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders
INPUT = "data/train.txt"
SIZES = [192000, 256000]
# 192k, 256k-- pushing over 128k ^^^
def train_one(vocab_size):
    tok = Tokenizer(models.BPE(unk_token="[UNK]"))
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=True)
    tok.decoder = decoders.ByteLevel()

    trainer = trainers.BpeTrainer(
        vocab_size=vocab_size,
        special_tokens=["[UNK]"],
        initial_alphabet=pre_tokenizers.ByteLevel.alphabet(),
        show_progress=True,
    )

    tok.train([INPUT], trainer)

    out_path = f"tokenizer_{vocab_size}.json"
    tok.save(out_path)
    print(f"saved {out_path}")

for size in SIZES:
    print(f"\n=== training vocab {size:,} ===")
    train_one(size)

print("\nAll done.")