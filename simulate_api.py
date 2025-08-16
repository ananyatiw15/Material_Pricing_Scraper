from flask import Flask, jsonify
import json

app = Flask(__name__)

with open('data/materials.json', encoding='utf-8') as f:
    materials = json.load(f)

@app.route('/materials/<category>')
def get_materials_by_category(category):
    filtered = [item for item in materials if item['category'] == category]
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=True)
