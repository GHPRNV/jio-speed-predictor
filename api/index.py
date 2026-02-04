# Flask API for Vercel
from flask import Flask, request, jsonify, send_from_directory
import pickle
import os

app = Flask(__name__, static_folder='../public', static_url_path='')

# Load the model
model = None

def load_model():
    global model
    try:
        model_path = os.path.join(os.path.dirname(__file__), '..', 'jio_speed_model.pkl')
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
    except FileNotFoundError:
        model = None

load_model()

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    data = request.get_json()
    signal_strength = data.get('signal_strength', -85)
    is_download = data.get('is_download', 1)
    
    # Make prediction
    import pandas as pd
    input_data = pd.DataFrame([[signal_strength, is_download]], columns=['signal_strength', 'is_download'])
    prediction_kbps = model.predict(input_data)[0]
    prediction_mbps = prediction_kbps / 1000
    
    # Determine quality
    if prediction_mbps > 15:
        quality = 'excellent'
        message = '🌟 Excellent! Good for 4K Streaming.'
    elif prediction_mbps > 5:
        quality = 'good'
        message = '✅ Good. Fine for HD Video and browsing.'
    else:
        quality = 'weak'
        message = '⚠️ Weak. Expect buffering and slow loads.'
    
    return jsonify({
        'speed_mbps': round(prediction_mbps, 2),
        'speed_kbps': int(prediction_kbps),
        'quality': quality,
        'message': message
    })

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok', 'model_loaded': model is not None})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
