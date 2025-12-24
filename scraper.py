"""
Pulse Coding Assignment – SaaS Review Scraper
Source: TrustRadius
Author: Sivaram Vinod
"""


import sys
import time
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

# -----------------------------
# Input handling
# -----------------------------
if len(sys.argv) != 5:
    print("Usage: python scraper.py <company> <start_date> <end_date> <source>")
    sys.exit(1)

company = sys.argv[1].lower()
start_date = sys.argv[2]
end_date = sys.argv[3]
source = sys.argv[4].lower()

if source != "trustradius":
    print("Supported source: trustradius")
    sys.exit(1)

# -----------------------------
# Selenium setup
# -----------------------------
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

all_reviews = []   # ✅ IMPORTANT: single list for all data

# -----------------------------
# Pagination loop
# -----------------------------
for page in range(1, 4):   # first 3 pages
    print(f"\nLoading page {page}...")

    url = f"https://www.trustradius.com/products/{company}/reviews?page={page}"
    driver.get(url)
    time.sleep(6)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    reviews = soup.find_all("article")

    print(f"Reviews found on page {page}: {len(reviews)}")

    for review in reviews:

        # TITLE
        title_tag = review.find("h2")
        title = title_tag.get_text(strip=True) if title_tag else ""

        # REVIEW TEXT (deep nested div heuristic)
        review_text = ""
        for div in review.find_all("div"):
            text = div.get_text(strip=True)
            if len(text) > 100:
                review_text = text
                break

        # REVIEW LINK
        link_tag = review.find("a", href=True)
        review_link = (
            "https://www.trustradius.com" + link_tag["href"]
            if link_tag and link_tag["href"].startswith("/reviews")
            else ""
        )

        if review_text:
            all_reviews.append({
                "title": title,
                "review": review_text,
                "date": "Not available on listing page",
                "rating": "Not available on listing page",
                "source": "TrustRadius",
                "review_link": review_link
            })

driver.quit()

# -----------------------------
# SAVE TO JSON (FINAL STEP)
# -----------------------------
print(f"\nTotal extracted reviews: {len(all_reviews)}")

if not all_reviews:
    print("⚠️ No reviews extracted, JSON will be empty.")

with open("output/reviews.json", "w", encoding="utf-8") as f:
    json.dump(all_reviews, f, indent=4, ensure_ascii=False)

print("✅ Reviews saved to output/reviews.json")
