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

@app.route('/search')
def search():
    query = request.args.get('q', '')
    card_type = request.args.get('type', 'spell')
    
    if not query:
        return jsonify({"results": []})
    
    try:
        if card_type == 'spell':
            response = requests.get(f"{DND_API_BASE}/spells")
        else:
            response = requests.get(f"{DND_API_BASE}/monsters")
        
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