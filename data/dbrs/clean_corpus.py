from bs4 import BeautifulSoup
import re

with open("data/dbrs/input.txt", "r") as f:
    raw = f.read()

# Strip HTML tags
soup = BeautifulSoup(raw, "html.parser")
text = soup.get_text(separator=" ")

# Clean whitespace and junk
text = re.sub(r'http\S+', '', text)          # remove URLs
text = re.sub(r'\s+', ' ', text)             # collapse whitespace
text = re.sub(r'[^\x00-\x7F]+', '', text)   # remove non-ASCII

# Split into chunks and filter short ones
chunks = [c.strip() for c in text.split("\n\n") if len(c.strip()) > 100]
clean = "\n\n".join(chunks)

with open("data/dbrs/input.txt", "w") as f:
    f.write(clean)

print(f"Done. {len(clean.split())} words after cleaning.")
print(f"\nSample:\n{clean[:500]}")
