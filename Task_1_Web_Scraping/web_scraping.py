
import requests
import pandas as pd

url = "https://dummyjson.com/products?limit=100"

response = requests.get(url)
data = response.json()

products = []

for product in data["products"]:
    products.append({
        "Product Name": product["title"],
        "Category": product["category"],
        "Price": product["price"],
        "Rating": product["rating"],
        "Stock": product["stock"]
    })

df = pd.DataFrame(products)

df.to_csv("products.csv", index=False)

print("Product data extracted successfully!")
print(df.head())
print("\nTotal Products:", len(df))
