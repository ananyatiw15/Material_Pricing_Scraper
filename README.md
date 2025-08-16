# Material Pricing Scraper

## Overview
This project is a Python-based web scraping and data structuring pipeline designed to extract renovation material pricing data from the Castorama website and structure it for pricing engine.
To accelerate the initial data extraction and overcome anti-bot protections, a Chrome extension was used for fast, reliable scraping of product listings. The raw extracted data was then cleaned, normalized, and structured by Python scripts to ensure a developer- and product-friendly JSON output.

## Features
- Scrapes multiple product categories: tiles, sinks, toilets, paint, vanities, showers.
- Handles pagination and dynamic content loading.
- Cleans and normalizes product names and prices.
- Outputs structured JSON ready for consumption by downstream APIs or vector databases.
- Includes modular config for flexible supplier and category control (`scraper_config.yaml`).
- Includes a simple Flask API simulation to serve structured data per category.
- Provides automated validation tests to ensure data quality.

## Repository Structure
├── scraper.py # Main scraping and data structuring script
├── simulate_api.py # Flask app simulating API responses
├── config/
│   └── scraper_config.yaml # Modular config for categories, supplier info, and output
├── data/
│   └── materials.json # Final structured product data JSON
├── tests/
│   └── test_scraper.py # Validation tests for data integrity and completeness


## Setup & Running Instructions

### 1. Install dependencies
pip install pandas pyyaml flask


### 2. Run the scraper
Ensure your raw CSV files are in `data/raw/` with correct filenames as per `scraper_config.yaml`, then run:
python scraper.py
This will generate cleaned, structured JSON in `data/materials.json`.

### 3. Run tests
Validate the output JSON with:
python tests/test_scraper.py


### 4. Run simulated API server
Start the Flask app to serve category-filtered data:
python simulate_api.py

Access e.g. `http://localhost:5000/materials/tiles` for tiles category data.

## Data Format & Assumptions
- `name`: cleaned product name, seller info removed.
- `category`: as per scraped category.
- `price`: normalized Euro price as a string with comma decimal separator.
- `currency`: always `"EUR"`.
- `product_url`: absolute product page URL.
- `brand`, `unit`, `pack_size`, `availability`: may be empty if data unavailable.
- `photo_url`: product image URL if available.
- `last_updated`: ISO timestamp the data was extracted.
- Products missing price or valid names are excluded.

## Handling Pagination & Anti-Bot
- Initial data extraction used manual interaction and browser extension.
- Scraper code is flexible for automation but site anti-bot protections limited fully automated scraping.
- Pagination handled by looping over known category CSV files collected manually or with extra automation.

## Future Improvements / Bonus Ideas
- Fully automate page scrolling and button clicks in Selenium.
- Expand supplier coverage (Leroy Merlin, ManoMano).
- Incorporate out-of-stock flags.
- Add data versioning with monthly refresh scheduling.
- Extend API to support advanced filtering, sorting, and vector DB ingestion.

## Author
Ananya Tiwari
Email: ananyatiwari1508@gmail.com




