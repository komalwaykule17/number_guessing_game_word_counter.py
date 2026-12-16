
import requests
from bs4 import BeautifulSoup
import json

# Website URL
url = "https://quotes.toscrape.com/"

try:
    # Send HTTP request
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Extract HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract quotes and authors
    data = []

    quotes = soup.find_all("div", class_="quote")

    for item in quotes:
        quote = item.find("span", class_="text").text
        author = item.find("small", class_="author").text

        data.append({
            "quote": quote,
            "author": author
        })

    # Save data into JSON file
    with open("headlines.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("Web scraping completed successfully!")
    print("Data saved in headlines.json")

    # Display extracted data
    for item in data:
        print(item["quote"])
        print("Author:", item["author"])
        print("-" * 40)

except requests.exceptions.RequestException as error:
    print("Website request failed:", error)
