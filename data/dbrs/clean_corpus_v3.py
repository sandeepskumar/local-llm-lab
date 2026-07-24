import re

with open("data/dbrs/input.txt", "r") as f:
    raw = f.read()

# Split on double spaces
chunks = [c.strip() for c in raw.split("  ") if len(c.strip()) > 30]
print(f"Total chunks: {len(chunks):,}")

# Only strip the worst legal boilerplate
filtered = [
    c for c in chunks
    if "shall mean" not in c
    and "shall have the meaning" not in c
    and "Lead Securitization" not in c
    and "Mortgage Loan" not in c
    and len(c) < 1000
]

print(f"After filtering: {len(filtered):,} chunks")

clean = "\n\n".join(filtered)
with open("data/dbrs/input.txt", "w") as f:
    f.write(clean)

print(f"Total words: {len(clean.split()):,}")
print(f"\nSample 1:\n{filtered[10]}")
print(f"\nSample 2:\n{filtered[50]}")
print(f"\nSample 3:\n{filtered[100]}")
