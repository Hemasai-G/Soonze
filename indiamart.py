





from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import random
import re

# Setup driver
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
driver = webdriver.Chrome( options=options)


#############################################
# EXTRACT UTILITY FUNCTIONS
#############################################

def parse_temp4_card(card, category_name):
    product = price = unit = seller = location = url = ""

    try:
        el = card.find_element(By.CSS_SELECTOR, "h2 a.prdtitle")
        product = el.text.strip()
        url = el.get_attribute("href")
    except: pass

    try:
        price = card.find_element(By.CSS_SELECTOR, ".prc").text.strip()
    except:
        price = "Ask Price"

    try:
        unit = card.find_element(By.CSS_SELECTOR, ".prcut").text.strip()
    except: pass

    try:
        seller = card.find_element(By.CSS_SELECTOR, ".wlc1 a").text.strip()
    except: pass

    try:
        location = card.find_element(By.CSS_SELECTOR, "section address span").text.strip()
    except: pass

    return {
        "Category": category_name,
        "ProductName": product,
        "Price": price,
        "Unit": unit,
        "Seller": seller,
        "Location": location,
        "URL": url
    }


def parse_layout_dft(card, category_name):
    product = price = unit = seller = location = url = ""

    try:
        link = card.find_element(By.CSS_SELECTOR, "a.container-sim")
        product = link.get_attribute("title") or link.find_element(By.TAG_NAME, "img").get_attribute("alt")
        url = link.get_attribute("href")
    except: pass

    try:
        price_text = card.find_element(By.CSS_SELECTOR, ".display-prc").text.strip()
        if "/" in price_text:
            price, unit = price_text.split("/", 1)
            price, unit = price.strip(), unit.strip()
        else:
            price = price_text
    except:
        price = "Ask Price"

    try:
        seller = card.find_element(By.CSS_SELECTOR, ".company-link").text.strip()
    except: pass

    try:
        location = card.find_element(By.CSS_SELECTOR, "address").text.strip()
    except: pass

    return {
        "Category": category_name,
        "ProductName": product,
        "Price": price,
        "Unit": unit,
        "Seller": seller,
        "Location": location,
        "URL": url
    }


#############################################
# CATEGORY PAGE SCRAPER
#############################################

def scrape_category(category_name, category_url):
    print(f"\n📂 Scraping Category: {category_name}")
    driver.get(category_url)
    time.sleep(3)

    rows = []

    # new layout cards
    cards_new = driver.find_elements(By.CSS_SELECTOR, ".layout-dft")
    for card in cards_new:
        rows.append(parse_layout_dft(card, category_name))

    # old layout cards
    cards_old = driver.find_elements(By.CSS_SELECTOR, "li.temp4-card")
    for card in cards_old:
        rows.append(parse_temp4_card(card, category_name))

    print(f"   ➜ Found {len(rows)} products")
    return rows


#############################################
# MAIN EXECUTION
#############################################

hub_url = "https://dir.indiamart.com/indianexporters/metal-pipe-bends.html"
driver.get(hub_url)
time.sleep(3)

# Collect categories from hub page
print("\n🔍 Collecting categories...")
category_links = []
boxes = driver.find_elements(By.CSS_SELECTOR, "li.box-new .boxN")

for box in boxes:
    try:
        link_el = box.find_element(By.CSS_SELECTOR, "a.slink")
        cat_name = link_el.text.strip()
        cat_url = link_el.get_attribute("href")
        category_links.append((cat_name, cat_url))
    except:
        pass

print(f"📌 Total Categories Found: {len(category_links)}")

# USER CHOICE:
while True:
    try:
        limit = int(input("\nHow many categories do you want to scrape? (e.g., 10, 20): "))
        break
    except:
        print("Invalid input, enter a number.")

if limit > len(category_links):
    limit = len(category_links)

print(f"➡ Scraping first {limit} categories...")
selected_categories = category_links[:limit]


#############################################
# SCRAPER LOOP
#############################################

final_rows = []

for name, url in selected_categories:
    final_rows.extend(scrape_category(name, url))

driver.quit()

# Save to CSV
df = pd.DataFrame(final_rows)
df.to_csv("indiamart_products.csv", index=False)
print("\n💾 Saved as: indiamart_products.csv")
print(f"📊 Total Rows: {len(df)}")

















# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import pandas as pd
# import time

# options = webdriver.ChromeOptions()
# options.add_argument("--headless=new")
# driver = webdriver.Chrome(options=options)

# url = "https://dir.indiamart.com/impcat/victaulic-type-coupling.html"
# driver.get(url)
# time.sleep(4)

# cards = driver.find_elements(By.CSS_SELECTOR, "li.temp4-card")

# rows = []

# for c in cards:
#     # product name
#     try:
#         name = c.find_element(By.CSS_SELECTOR, "h2 a.prdtitle").text.strip()
#     except:
#         name = ""
    
#     # product url
#     try:
#         product_url = c.find_element(By.CSS_SELECTOR, "h2 a.prdtitle").get_attribute("href")
#     except:
#         product_url = ""
    
#     # price
#     try:
#         price = c.find_element(By.CSS_SELECTOR, ".card-meta .prc").text.strip()
#     except:
#         price = ""
    
#     # unit
#     try:
#         unit = c.find_element(By.CSS_SELECTOR, ".card-meta .prcut").text.strip()
#     except:
#         unit = ""
    
#     # seller name
#     try:
#         seller = c.find_element(By.CSS_SELECTOR, "div.wlc1 a").text.strip()
#     except:
#         seller = ""
    
#     # location
#     try:
#         location = c.find_element(By.CSS_SELECTOR, "section address span").text.strip()
#     except:
#         location = ""
    
#     rows.append({
#         "Product Name": name,
#         "Price": price,
#         "Unit": unit,
#         "Seller": seller,
#         "Location": location,
#         "Product URL": product_url
#     })

# driver.quit()

# df = pd.DataFrame(rows)
# df.to_csv("indiamart_products.csv", index=False)

# print("Saved -> indiamart_products.csv")




















# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import pandas as pd
# import time

# options = webdriver.ChromeOptions()
# options.add_argument("--headless=new")
# driver = webdriver.Chrome(options=options)

# start_url = "https://dir.indiamart.com/indianexporters/metal-pipe-bends.html"
# driver.get(start_url)
# time.sleep(3)

# category_links = []

# boxes = driver.find_elements(By.CSS_SELECTOR, "li.box-new .boxN")
# for box in boxes:
#     try:
#         link_el = box.find_element(By.CSS_SELECTOR, "a.slink")
#         category_name = link_el.text.strip()
#         category_url = link_el.get_attribute("href")
#         category_links.append((category_name, category_url))
#     except:
#         pass

# print(f"Found {len(category_links)} categories")

# results = []

# # --- scrape each category ---
# for cat_name, cat_url in category_links:
#     print(f"\nScraping Category: {cat_name}")
#     driver.get(cat_url)
#     time.sleep(4)

#     cards = driver.find_elements(By.CSS_SELECTOR, "li.temp4-card")

#     for c in cards:
#         try:
#             product_name = c.find_element(By.CSS_SELECTOR, "h2 a.prdtitle").text.strip()
#         except:
#             product_name = ""

#         try:
#             product_url = c.find_element(By.CSS_SELECTOR, "h2 a.prdtitle").get_attribute("href")
#         except:
#             product_url = ""

#         try:
#             price = c.find_element(By.CSS_SELECTOR, ".card-meta .prc").text.strip()
#         except:
#             price = ""

#         try:
#             unit = c.find_element(By.CSS_SELECTOR, ".card-meta .prcut").text.strip()
#         except:
#             unit = ""

#         try:
#             seller = c.find_element(By.CSS_SELECTOR, "div.wlc1 a").text.strip()
#         except:
#             seller = ""

#         try:
#             location = c.find_element(By.CSS_SELECTOR, "section address span").text.strip()
#         except:
#             location = ""

#         results.append({
#             "Category": cat_name,
#             "Product Name": product_name,
#             "Price": price,
#             "Unit": unit,
#             "Seller": seller,
#             "Location": location,
#             "URL": product_url
#         })

# driver.quit()

# df = pd.DataFrame(results)
# df.to_csv("indiamart_category_products.csv", index=False)

# print("\nDone! Saved indiamart_category_products.csv")











