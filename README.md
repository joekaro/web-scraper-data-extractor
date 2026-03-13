# Web Scraper Data Extractor

A lightweight Python web scraping tool that extracts structured data from websites and converts it into machine-readable datasets.

## Features

- Automated web data extraction
- DOM parsing using BeautifulSoup
- Structured data export (JSON / CSV)
- Basic error handling and retry safety
- Clean and simple scraper architecture

## Tech Stack

- Python
- Requests
- BeautifulSoup
- Pandas

## Example Use Case

The scraper extracts product data including:

- Title
- Price
- Availability

Data is exported into:

- JSON
- CSV

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the scraper:

python scraper.py
