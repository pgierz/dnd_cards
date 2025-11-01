from flask import Flask, render_template, request, send_file, jsonify
import requests
import io
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration
import tempfile
import os

app = Flask(__name__)

DND_API_BASE = "https://www.dnd5eapi.co/api/2014"
OPEN5E_API_BASE = "https://api.open5e.com"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/spell/<spell_index>')
def spell_card(spell_index):
    try:
        response = requests.get(f"{DND_API_BASE}/spells/{spell_index}")
        response.raise_for_status()
        spell = response.json()
        return render_template('spell_card.html', spell=spell)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch spell: {str(e)}"}), 404

@app.route('/monster/<monster_index>')
def monster_card(monster_index):
    try:
        response = requests.get(f"{DND_API_BASE}/monsters/{monster_index}")
        response.raise_for_status()
        monster = response.json()
        return render_template('monster_card.html', monster=monster)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch monster: {str(e)}"}), 404

@app.route('/spell/<spell_index>/pdf')
def spell_card_pdf(spell_index):
    try:
        response = requests.get(f"{DND_API_BASE}/spells/{spell_index}")
        response.raise_for_status()
        spell = response.json()
        
        html_string = render_template('spell_card.html', spell=spell)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{spell['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch spell: {str(e)}"}), 404

@app.route('/monster/<monster_index>/pdf')
def monster_card_pdf(monster_index):
    try:
        response = requests.get(f"{DND_API_BASE}/monsters/{monster_index}")
        response.raise_for_status()
        monster = response.json()
        
        html_string = render_template('monster_card.html', monster=monster)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{monster['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch monster: {str(e)}"}), 404

@app.route('/equipment/<equipment_index>')
def equipment_card(equipment_index):
    try:
        response = requests.get(f"{DND_API_BASE}/equipment/{equipment_index}")
        response.raise_for_status()
        equipment = response.json()
        return render_template('equipment_card.html', equipment=equipment)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch equipment: {str(e)}"}), 404

@app.route('/equipment/<equipment_index>/pdf')
def equipment_card_pdf(equipment_index):
    try:
        response = requests.get(f"{DND_API_BASE}/equipment/{equipment_index}")
        response.raise_for_status()
        equipment = response.json()
        
        html_string = render_template('equipment_card.html', equipment=equipment)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{equipment['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch equipment: {str(e)}"}), 404

@app.route('/magic-items/<item_index>')
def magic_item_card(item_index):
    try:
        response = requests.get(f"{DND_API_BASE}/magic-items/{item_index}")
        response.raise_for_status()
        magic_item = response.json()
        return render_template('magic_item_card.html', magic_item=magic_item)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch magic item: {str(e)}"}), 404

@app.route('/magic-items/<item_index>/pdf')
def magic_item_card_pdf(item_index):
    try:
        response = requests.get(f"{DND_API_BASE}/magic-items/{item_index}")
        response.raise_for_status()
        magic_item = response.json()
        
        html_string = render_template('magic_item_card.html', magic_item=magic_item)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{magic_item['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch magic item: {str(e)}"}), 404

@app.route('/class/<class_index>')
def class_card(class_index):
    try:
        response = requests.get(f"{DND_API_BASE}/classes/{class_index}")
        response.raise_for_status()
        class_data = response.json()
        return render_template('class_card.html', class_data=class_data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch class: {str(e)}"}), 404

@app.route('/class/<class_index>/pdf')
def class_card_pdf(class_index):
    try:
        response = requests.get(f"{DND_API_BASE}/classes/{class_index}")
        response.raise_for_status()
        class_data = response.json()
        
        html_string = render_template('class_card.html', class_data=class_data)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{class_data['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch class: {str(e)}"}), 404

@app.route('/race/<race_index>')
def race_card(race_index):
    try:
        response = requests.get(f"{DND_API_BASE}/races/{race_index}")
        response.raise_for_status()
        race = response.json()
        return render_template('race_card.html', race=race)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch race: {str(e)}"}), 404

@app.route('/race/<race_index>/pdf')
def race_card_pdf(race_index):
    try:
        response = requests.get(f"{DND_API_BASE}/races/{race_index}")
        response.raise_for_status()
        race = response.json()
        
        html_string = render_template('race_card.html', race=race)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{race['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch race: {str(e)}"}), 404

@app.route('/background/<background_index>')
def background_card(background_index):
    try:
        response = requests.get(f"{DND_API_BASE}/backgrounds/{background_index}")
        response.raise_for_status()
        background = response.json()
        return render_template('background_card.html', background=background)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch background: {str(e)}"}), 404

@app.route('/background/<background_index>/pdf')
def background_card_pdf(background_index):
    try:
        response = requests.get(f"{DND_API_BASE}/backgrounds/{background_index}")
        response.raise_for_status()
        background = response.json()
        
        html_string = render_template('background_card.html', background=background)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{background['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch background: {str(e)}"}), 404

@app.route('/feat/<feat_index>')
def feat_card(feat_index):
    try:
        response = requests.get(f"{DND_API_BASE}/feats/{feat_index}")
        response.raise_for_status()
        feat = response.json()
        return render_template('feat_card.html', feat=feat)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch feat: {str(e)}"}), 404

@app.route('/feat/<feat_index>/pdf')
def feat_card_pdf(feat_index):
    try:
        response = requests.get(f"{DND_API_BASE}/feats/{feat_index}")
        response.raise_for_status()
        feat = response.json()
        
        html_string = render_template('feat_card.html', feat=feat)
        pdf_buffer = io.BytesIO()
        
        font_config = FontConfiguration()
        html = HTML(string=html_string)
        css = CSS(string=get_card_css())
        html.write_pdf(pdf_buffer, stylesheets=[css], font_config=font_config)
        
        pdf_buffer.seek(0)
        
        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"{feat['name']}_card.pdf",
            mimetype='application/pdf'
        )
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch feat: {str(e)}"}), 404

# Hint endpoints
@app.route('/classes/')
def classes_list():
    try:
        response = requests.get(f"{DND_API_BASE}/classes")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch classes: {str(e)}"}), 500

@app.route('/features/')
def features_list():
    try:
        response = requests.get(f"{DND_API_BASE}/features")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch features: {str(e)}"}), 500

@app.route('/spells/')
def spells_list():
    name = request.args.get('name')
    try:
        response = requests.get(f"{DND_API_BASE}/spells")
        response.raise_for_status()
        data = response.json()
        
        if name:
            # Filter by name if provided
            filtered_results = []
            if 'results' in data:
                for spell in data['results']:
                    if name.lower().replace('+', ' ') in spell['name'].lower():
                        filtered_results.append(spell)
            data['results'] = filtered_results
        
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch spells: {str(e)}"}), 500

@app.route('/equipment/')
def equipment_list():
    try:
        response = requests.get(f"{DND_API_BASE}/equipment")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch equipment: {str(e)}"}), 500

@app.route('/magic-items/')
def magic_items_list():
    try:
        response = requests.get(f"{DND_API_BASE}/magic-items")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch magic items: {str(e)}"}), 500

@app.route('/races/')
def races_list():
    try:
        response = requests.get(f"{DND_API_BASE}/races")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch races: {str(e)}"}), 500

@app.route('/backgrounds/')
def backgrounds_list():
    try:
        response = requests.get(f"{DND_API_BASE}/backgrounds")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch backgrounds: {str(e)}"}), 500

@app.route('/feats/')
def feats_list():
    try:
        response = requests.get(f"{DND_API_BASE}/feats")
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch feats: {str(e)}"}), 500

@app.route('/browse/<content_type>')
def browse_content(content_type):
    """
    Browse all available content of a specific type
    Supports: spells, monsters, equipment, magic-items, classes, races, backgrounds, feats
    """
    endpoint_map = {
        'spells': 'spells',
        'monsters': 'monsters', 
        'equipment': 'equipment',
        'magic-items': 'magic-items',
        'classes': 'classes',
        'races': 'races',
        'backgrounds': 'backgrounds',
        'feats': 'feats'
    }
    
    if content_type not in endpoint_map:
        return jsonify({"error": "Invalid content type"}), 400
        
    try:
        response = requests.get(f"{DND_API_BASE}/{endpoint_map[content_type]}")
        response.raise_for_status()
        data = response.json()
        
        # Add metadata about the content type
        data['content_type'] = content_type
        data['total_count'] = len(data.get('results', []))
        
        return jsonify(data)
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to fetch {content_type}: {str(e)}"}), 500

@app.route('/search')
def search():
    query = request.args.get('q', '')
    card_type = request.args.get('type', 'spell')
    
    if not query:
        return jsonify({"results": []})
    
    try:
        # Map card types to API endpoints
        endpoint_map = {
            'spell': 'spells',
            'monster': 'monsters',
            'equipment': 'equipment',
            'magic-item': 'magic-items',
            'class': 'classes',
            'race': 'races',
            'background': 'backgrounds',
            'feat': 'feats'
        }
        
        endpoint = endpoint_map.get(card_type, 'spells')
        response = requests.get(f"{DND_API_BASE}/{endpoint}")
        
        response.raise_for_status()
        data = response.json()
        
        # Filter results based on query
        filtered_results = []
        if 'results' in data:
            for item in data['results']:
                if query.lower() in item['name'].lower():
                    filtered_results.append(item)
        
        return jsonify({"results": filtered_results})
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Search failed: {str(e)}"}), 500

def get_card_css():
    return """
    @page {
        size: 2.5in 3.5in;
        margin: 0.1in;
    }
    
    body {
        font-family: Arial, sans-serif;
        font-size: 8pt;
        margin: 0;
        padding: 0;
        width: 2.3in;
        height: 3.3in;
        overflow: hidden;
    }
    
    .card {
        border: 2px solid #8B4513;
        border-radius: 8px;
        padding: 0.1in;
        height: 100%;
        box-sizing: border-box;
        background: linear-gradient(135deg, #f5f5dc 0%, #fff8dc 100%);
    }
    
    .card-header {
        text-align: center;
        border-bottom: 1px solid #8B4513;
        padding-bottom: 2px;
        margin-bottom: 4px;
    }
    
    .card-title {
        font-size: 10pt;
        font-weight: bold;
        margin: 0;
        color: #8B4513;
    }
    
    .card-subtitle {
        font-size: 7pt;
        font-style: italic;
        margin: 0;
        color: #666;
    }
    
    .card-content {
        font-size: 7pt;
        line-height: 1.2;
    }
    
    .stat-block {
        margin: 2px 0;
    }
    
    .stat-name {
        font-weight: bold;
        color: #8B4513;
    }
    
    .description {
        margin-top: 4px;
        font-size: 6pt;
        line-height: 1.1;
    }
    """

if __name__ == '__main__':
    app.run(debug=True)