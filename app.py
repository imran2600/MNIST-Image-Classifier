from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import numpy as np
import tensorflow as tf
from PIL import Image
import io
import base64
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Load the trained model
try:
    model = tf.keras.models.load_model('mnist_model.h5')
    print("✓ Model loaded successfully!")
except FileNotFoundError:
    print("✗ Model file not found. Please save your model as 'mnist_model.h5'")
    model = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image):
    """Convert image to 28x28 grayscale and normalize"""
    if image.mode != 'L':
        image = image.convert('L')
    
    # Resize to 28x28
    image = image.resize((28, 28), Image.Resampling.LANCZOS)
    
    # Convert to numpy array
    img_array = np.array(image, dtype=np.float32)
    
    # Normalize to 0-1 range
    img_array = img_array / 255.0
    
    # Flatten to 784 values
    img_flattened = img_array.flatten()
    
    return img_flattened

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file format. Use PNG, JPG, JPEG, GIF, or BMP'}), 400
        
        # Read and process image
        image = Image.open(io.BytesIO(file.read()))
        
        # Preprocess
        img_data = preprocess_image(image)
        
        # Reshape for model
        img_input = img_data.reshape(1, 784)
        
        # Predict
        prediction = model.predict(img_input, verbose=0)
        predicted_digit = np.argmax(prediction[0])
        confidence = float(prediction[0][predicted_digit]) * 100
        
        # Get all probabilities for chart
        probabilities = {str(i): float(prediction[0][i]) * 100 for i in range(10)}
        
        return jsonify({
            'predicted_digit': int(predicted_digit),
            'confidence': round(confidence, 2),
            'probabilities': probabilities,
            'success': True
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/predict-canvas', methods=['POST'])
def predict_canvas():
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.json
        
        if 'image' not in data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Decode base64 image
        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Preprocess
        img_data = preprocess_image(image)
        
        # Reshape for model
        img_input = img_data.reshape(1, 784)
        
        # Predict
        prediction = model.predict(img_input, verbose=0)
        predicted_digit = np.argmax(prediction[0])
        confidence = float(prediction[0][predicted_digit]) * 100
        
        # Get all probabilities
        probabilities = {str(i): float(prediction[0][i]) * 100 for i in range(10)}
        
        return jsonify({
            'predicted_digit': int(predicted_digit),
            'confidence': round(confidence, 2),
            'probabilities': probabilities,
            'success': True
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)