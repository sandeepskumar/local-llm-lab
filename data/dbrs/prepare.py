import os
import pickle
import numpy as np

with open("data/dbrs/input.txt", "r") as f:
    data = f.read()

print(f"Total characters: {len(data):,}")

# Build vocabulary from unique characters
chars = sorted(list(set(data)))
vocab_size = len(chars)
print(f"Vocab size: {vocab_size}")

# Character to integer mappings
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}

# Encode entire corpus
encoded = np.array([stoi[c] for c in data], dtype=np.uint16)

# 90/10 train/val split
n = len(encoded)
train = encoded[:int(n*0.9)]
val = encoded[int(n*0.9):]

train.tofile("data/dbrs/train.bin")
val.tofile("data/dbrs/val.bin")

# Save vocab metadata
meta = {"vocab_size": vocab_size, "itos": itos, "stoi": stoi}
with open("data/dbrs/meta.pkl", "wb") as f:
    pickle.dump(meta, f)

print(f"Train: {len(train):,} tokens")
print(f"Val:   {len(val):,} tokens")
print("Done.")
