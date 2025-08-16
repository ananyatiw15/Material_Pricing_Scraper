


import json
import re

with open('paste.txt', encoding='utf-8') as f:
    products = json.load(f)

for product in products:
    price = product.get('price', '').strip()
    # Remove all spaces, replace non-standard thousands separator (e.g., non-breaking space)
    price = re.sub(r'\s*[\u202f\u00a0 ]', '', price)
    # Replace double commas with single comma
    price = price.replace(',,', ',')
    # Remove any leading/trailing commas
    price = price.strip(',')
    product['price'] = price

with open('data/materials_clean.json', 'w', encoding='utf-8') as fout:
    json.dump(products, fout, ensure_ascii=False, indent=2)

print("Cleaned materials.json written to data/materials_clean.json")
