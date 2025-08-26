import requests
from bs4 import BeautifulSoup

def fetch_quotes(url="https://quotes.toscrape.com/"):
    page = requests.get(url)
    soup = BeautifulSoup(page.text, "html.parser")
    quotes = []
    for q in soup.find_all("span", class_="text"):
        quotes.append(q.text)
    return quotes

if __name__ == "__main__":
    sample_quotes = fetch_quotes()
    for q in sample_quotes[:5]:
        print(q)
