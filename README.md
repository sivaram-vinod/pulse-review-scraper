# Pulse Coding Assignment – SaaS Review Scraper

## Overview
This project implements a Python-based review scraper for SaaS products.  
Due to aggressive bot protection and CAPTCHA enforcement on platforms such as G2 and Capterra, **TrustRadius** was selected as a reliable and ethical review source.

The scraper uses **Selenium** to render JavaScript-driven pages and **BeautifulSoup** to extract structured review data, which is saved in JSON format.

---

## Features
- Scrapes SaaS product reviews from TrustRadius
- Handles JavaScript-rendered content using Selenium
- Supports pagination (multiple review pages)
- Outputs clean, structured JSON
- Ethical and reproducible scraping approach

---

## Tech Stack
- Python 3.11+
- Selenium
- BeautifulSoup
- Chrome WebDriver
- webdriver-manager

---

## Project Structure
pulse-review-scraper/
├── scraper.py
├── requirements.txt
├── README.md
├── output/
│ └── reviews.json
└── venv/ (ignored in Git)


---

## Setup Instructions

### 1. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate

2. Install dependencies
pip install -r requirements.txt

Usage
python scraper.py <company> <start_date> <end_date> trustradius

Example
python scraper.py zoom 2024-01-01 2024-06-30 trustradius

Output Format
output/reviews.json

Sample Output
[
  {
    "title": "Zoom AI Companion",
    "review": "We are still and we don't save documents into Zoom Workplace...",
    "date": "Not available on listing page",
    "rating": "Not available on listing page",
    "source": "TrustRadius",
    "review_link": "https://www.trustradius.com/reviews/..."
  }
]

Notes & Assumptions

TrustRadius listing pages do not expose review dates and ratings directly.

This limitation is transparently documented.

The scraper respects ethical scraping practices and avoids bypassing CAPTCHA-protected sites.

Limitations

Date and rating are not available without visiting individual review pages.

Only TrustRadius is supported for reliability and consistency.

Author

Sivaram Vinod

