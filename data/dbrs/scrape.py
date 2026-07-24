import requests
from bs4 import BeautifulSoup
import time
import os

os.makedirs("data/dbrs", exist_ok=True)

BASE_URL = "https://www.dbrsmorningstar.com/research/type/press-releases?page={}"
all_text = []

for page in range(1, 20):
    print(f"Scraping page {page}...")
    res = requests.get(BASE_URL.format(page), headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(res.text, "html.parser")
    
    links = [a["href"] for a in soup.select("a.research-title") if a.get("href")]
    
    for link in links:
        full_url = "https://www.dbrsmorningstar.com" + link
        try:
            r = requests.get(full_url, headers={"User-Agent": "Mozilla/5.0"})
            s = BeautifulSoup(r.text, "html.parser")
            body = s.select_one("div.research-body")
            if body:
                all_text.append(body.get_text(separator=" ").strip())
            time.sleep(1)
        except:
            continue

with open("data/dbrs/input.txt", "w") as f:
    f.write("\n\n".join(all_text))

print(f"Done. {len(all_text)} press releases saved.")
