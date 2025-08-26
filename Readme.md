# Quote Extractor

A mini project to scrape quotes from [quotes.toscrape.com](https://quotes.toscrape.com) and store them in MongoDB.

## Features
- Scrapes 100+ quotes using BeautifulSoup
- Stores extracted data in MongoDB
- Allows querying stored quotes

## Tech Stack
- Python
- BeautifulSoup
- Requests
- MongoDB (via PyMongo)

## Setup Instructions
1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
3. Make sure MongoDB is running locally
4. Run the project:
    python src/main.py