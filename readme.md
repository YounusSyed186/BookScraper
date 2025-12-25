# Books to Scrape Web Scraper

A simple Python web scraper that extracts book information from [Books to Scrape](http://books.toscrape.com/) — a static website designed for learning web scraping. This scraper collects the **title**, **price**, and **product link** for the first 10 books and saves the data into a CSV file.

---

## Features

- Scrapes **book title**, **price**, and **link**  
- Handles **network errors** and missing elements gracefully  
- Saves data to **CSV** for easy analysis  
- Works entirely with **static HTML** (no Selenium or Playwright needed)  
- Lightweight and fast

---

## Requirements

- Python 3.6 or above  
- Python libraries: `requests`, `beautifulsoup4`, `pandas`

### Install dependencies:

```bash
pip install requests beautifulsoup4 pandas
