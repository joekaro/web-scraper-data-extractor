import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://books.toscrape.com/"

def scrape_books():
    try:
        response = requests.get(URL)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        books = []
        items = soup.select(".product_pod")

        for item in items:
            title = item.h3.a["title"]
            price = item.select_one(".price_color").text
            availability = item.select_one(".availability").text.strip()

            books.append({
                "title": title,
                "price": price,
                "availability": availability
            })

        return books

    except Exception as e:
        print("Error occurred:", e)
        return []

def save_data(data):
    df = pd.DataFrame(data)

    df.to_json("output.json", orient="records", indent=4)
    df.to_csv("output.csv", index=False)

    print("Data saved successfully")

if __name__ == "__main__":
    data = scrape_books()

    if data:
        save_data(data)
