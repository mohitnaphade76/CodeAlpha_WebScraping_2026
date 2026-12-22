
import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []

for item in soup.select(".quote"):
    quote = item.select_one(".text").get_text(strip=True)
    author = item.select_one(".author").get_text(strip=True)
    tags = [tag.get_text(strip=True) for tag in item.select(".tag")]

    quotes_data.append({
        "Quote": quote,
        "Author": author,
        "Tags": ", ".join(tags)
    })

df = pd.DataFrame(quotes_data)
df.to_csv("scraped_quotes.csv", index=False)

print("HTML scraping completed successfully!")
print(df.head())
print("Total records:", len(df))
