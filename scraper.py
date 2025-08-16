import pandas as pd
import json
import os
from datetime import datetime
import re
import yaml



    
category_files = {
    "tiles": "tiles.csv",
    "sinks": "sinks.csv",
    "toilets": "toilets.csv",
    "paint": "paint.csv",
    "vanities": "vanities.csv",
    "showers": "shower.csv",  # adjust filename if needed
}

raw_folder = 'data/raw'
output_file = 'data/materials.json'

def clean_price(major, minor):
    major_str = str(major).strip() if pd.notna(major) else ''
    minor_str = str(minor).strip() if pd.notna(minor) else ''
    if major_str and minor_str:
        price = f"{major_str},{minor_str}"
    elif major_str:
        price = major_str
    else:
        price = ''

    # Additional cleaning: Remove spaces and double commas if any
    if price:
        price = re.sub(r'[\s\u202f\u00a0\u00A0]+', '', price)  # remove various spaces
        price = price.replace(',,', ',')
        price = price.strip(',')

    return price

def clean_product_name(name):
    if not name:
        return ""
    name_cleaned = re.split(r'Vendu et expédié par', name)[0]
    return name_cleaned.strip()

def looks_like_valid_name(name):
    return bool(name) and len(name) > 2  # Basic check, adjust if needed

products = []

for category, filename in category_files.items():
    filepath = os.path.join(raw_folder, filename)
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}, skipping category '{category}'.")
        continue

    print(f"Processing category '{category}'...")
    df = pd.read_csv(filepath, encoding='utf-8')

    for _, row in df.iterrows():
        raw_name = str(row.get('mb-sm', '')).strip()
        name = clean_product_name(raw_name)

        if not looks_like_valid_name(name):
            continue

        price = clean_price(row.get('font-bold'), row.get('font-bold 2'))
        if not price:
            continue

        product = {
            "name": name,
            "category": category,
            "price": price,
            "currency": "EUR",
            "product_url": str(row.get('flex href', '')).strip(),
            "brand": "",  # Optional: extract brand if available
            "unit": "",
            "pack_size": "",
            "photo_url": str(row.get('absolute src', '')).strip(),
            "availability": "",
            "last_updated": datetime.now().isoformat()
        }
        products.append(product)

print(f"Total valid products processed: {len(products)}")

os.makedirs(os.path.dirname(output_file), exist_ok=True)

# Only keep products with non-empty photo_url
products = [p for p in products if p.get('photo_url', '').strip()]
    


with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(products, f, ensure_ascii=False, indent=2)

print(f"Cleaned data saved to {output_file}")
