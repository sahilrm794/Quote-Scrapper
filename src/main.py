from scraper import fetch_quotes
from db import insert_quotes, get_quotes

if __name__ == "__main__":
    # Step 1: Scrape quotes
    quotes = fetch_quotes()
    print(f"Scraped {len(quotes)} quotes.")

    # Step 2: Store in MongoDB
    insert_quotes(quotes)
    print("Quotes inserted into MongoDB.")

    # Step 3: Query from MongoDB
    sample = get_quotes(3)
    print("Sample Quotes:")
    for q in sample:
        print("-", q)
