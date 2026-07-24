from bs4 import BeautifulSoup
import re

with open("data/dbrs/input.txt", "r") as f:
    raw = f.read()

# Split on double newlines (chunk boundaries from ChromaDB)
chunks = raw.split("\n\n")
print(f"Raw chunks: {len(chunks):,}")

clean_chunks = []
for chunk in chunks:
    # Strip HTML
    soup = BeautifulSoup(chunk, "html.parser")
    text = soup.get_text(separator=" ").strip()
    
    # Remove URLs
    text = re.sub(r'http\S+', '', text)
    # Collapse whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    # Remove non-ASCII
    text = re.sub(r'[^\x00-\x7F]+', '', text)
    
    # Filter out legal boilerplate and junk
    skip = [
        "shall mean", "shall have the meaning", "Lead Securitization",
        "Mortgage Loan", "CBMi", "rss/articles", "oc=5"
    ]
    if any(s in text for s in skip):
        continue
    if len(text) < 40 or len(text) > 800:
        continue
        
    clean_chunks.append(text)

print(f"Clean chunks: {len(clean_chunks):,}")
print(f"\nSample 1:\n{clean_chunks[0]}")
print(f"\nSample 2:\n{clean_chunks[100]}")
print(f"\nSample 3:\n{clean_chunks[500]}")

clean = "\n\n".join(clean_chunks)
with open("data/dbrs/input.txt", "w") as f:
    f.write(clean)

print(f"\nDone. {len(clean.split()):,} words saved.")
