import chromadb
import os

client = chromadb.PersistentClient(path="/Users/Sandeep/credit-rating-intelligence-agent/data/vectorstore")

collections = client.list_collections()
print("Collections found:", [c.name for c in collections])

for collection in collections:
    col = client.get_collection(collection.name)
    results = col.get(include=["documents"])
    docs = results["documents"]
    print(f"Collection '{collection.name}': {len(docs)} chunks")
    
    with open(f"data/dbrs/input.txt", "w") as f:
        f.write("\n\n".join(docs))
    
    print(f"Sample:\n{docs[0][:300]}")

print("Done. Saved to data/dbrs/input.txt")
