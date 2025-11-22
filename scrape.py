import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "http://quotes.toscrape.com/page/{}/"
pages_to_scrape = 10  # first 10 pages (~100 quotes)
data = []

for page in range(1, pages_to_scrape + 1):
    url = BASE_URL.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.select("div.quote")

    for q in quotes:
        text = q.select_one("span.text").get_text(strip=True)
        author = q.select_one("small.author").get_text(strip=True)
        tags = [t.get_text(strip=True) for t in q.select("div.tags a.tag")]

        data.append({
            "text": text,
            "author": author,
            "tags": ", ".join(tags)
        })

    print(f"Scraped page {page}")
    time.sleep(1)

# Save to CSV
with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

print(f"\n✅ Scraped {len(data)} quotes and saved to quotes.csv")
