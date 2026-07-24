import re

with open("data/dbrs/input.txt", "r") as f:
    raw = f.read()

# Split on double spaces — natural article boundary
articles = [a.strip() for a in raw.split("  ") if len(a.strip()) > 50]
print(f"Total chunks: {len(articles):,}")

# Keep only chunks with rating action language
keywords = [
    "rating", "downgrade", "upgrade", "affirm", "assign",
    "outlook", "stable", "negative", "positive", "watch",
    "BBB", "AAA", "CCC", "BB", "AA", "trend"
]

filtered = [
    a for a in articles
    if any(k.lower() in a.lower() for k in keywords)
    and len(a) < 500          # skip long legal boilerplate
    and "shall mean" not in a  # skip legal definitions
    and "Agreement" not in a   # skip contract language
]

print(f"Filtered chunks: {len(filtered):,}")
print(f"\nSample 1:\n{filtered[0]}")
print(f"\nSample 2:\n{filtered[1]}")
print(f"\nSample 3:\n{filtered[2]}")

clean = "\n\n".join(filtered)
with open("data/dbrs/input.txt", "w") as f:
    f.write(clean)

print(f"\nDone. {len(clean.split()):,} words saved.")
