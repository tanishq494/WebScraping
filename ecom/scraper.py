import json

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
import pandas as pd

URL = "https://www.myntra.com/sneaker?f=Brand%3ANew%20Balance%3A%3AGender%3Amen%2Cmen%20women&rawQuery=sneaker"

# ---------- Setup browser ----------
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("start-maximized")

driver = webdriver.Chrome(options=options)
driver.get(URL)

print("Loading page...")
time.sleep(8)

# ---------- Wait until data loads ----------
data = None
for _ in range(20):
    data = driver.execute_script("return window.__myx")
    if data:
        break
    time.sleep(1)

if not data:
    driver.quit()
    raise Exception("Page data not loaded!")

total_products = data["searchData"]["results"]["totalCount"]
print("Total products:", total_products)

# ---------- Scroll until all products load ----------
print("Scrolling to load all products...")

last_count = 0

while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    data = driver.execute_script("return window.__myx")
    products = data["searchData"]["results"]["products"]

    if len(products) == last_count:
        break

    last_count = len(products)
    print("Loaded:", last_count)

    
# print(json.dumps(
#     data["searchData"]["results"]["products"],
#     indent=2
# ))

# ---------- Extract data ----------
print("Extracting products...")

products = data["searchData"]["results"]["products"]

rows = []

for p in products:

    rows.append({
        "id": p.get("productId"),
        "name": p.get("productName"),
        "brand": p.get("brand"),
        "price": p.get("price"),
        "discounted_price": p.get("discountedPrice"),
        "rating": round(p.get("rating"), 1) if p.get("rating") else None,
        "rating_count": p.get("ratingCount"),
        "url": "https://www.myntra.com/" + p.get("landingPageUrl",""),
    })

# ---------- Save to CSV ----------
df = pd.DataFrame(rows)
df.to_csv("./ecom/data/myntra_products.csv", index=False)

print("Saved", len(rows), "products to myntra_products.csv")

driver.quit()