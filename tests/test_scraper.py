import json

def validate_materials_json():
    
    with open('data/materials.json', encoding='utf-8') as f:
        data = json.load(f)
    assert isinstance(data, list), "materials.json must be a list of products"
    assert len(data) >= 100, "Should have at least 100 products"
    required_fields = ["name", "category", "price", "currency", "product_url", "last_updated"]  # Only strictly required fields
    for item in data:
        for field in required_fields:
            assert field in item, f"Missing field: {field}"
            assert item[field] != "", f"Empty value for: {field}"
    # Optional fields (like 'photo_url') can be present but empty
    print("materials.json passed the basic tests!")

if __name__ == "__main__":
    validate_materials_json()
