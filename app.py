
from flask import Flask, render_template, jsonify
import os, json, time

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

SENSOR_FILE = os.path.join(DATA_DIR, 'sensors.json')
ALERTS_FILE = os.path.join(DATA_DIR, 'alerts.json')

def read_json(path, default):
    try:
        with open(path,'r') as f:
            return json.load(f)
    except Exception:
        return default

@app.route('/api/sensors')
def sensors_api():
    data = read_json(SENSOR_FILE, {"sensors": []})
    return jsonify(data)

@app.route('/api/alerts')
def alerts_api():
    data = read_json(ALERTS_FILE, {"alerts": []})
    return jsonify(data)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    print('Starting Flask app on http://127.0.0.1:5000')
    app.run(debug=True)
