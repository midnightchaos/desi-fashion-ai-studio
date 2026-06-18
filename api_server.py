"""
Flask API Server for FashionAI Studio
Connects the React frontend with Python AI backend
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from api.huggingface import HuggingFaceAPI
import base64
from io import BytesIO
from PIL import Image

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Initialize AI API
ai_api = HuggingFaceAPI()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'FashionAI API is running'})

@app.route('/api/generate/prompt', methods=['POST'])
def generate_from_prompt():
    """
    Generate fashion design from text prompt
    
    Request body:
    {
        "prompt": "A flowing summer dress with floral patterns"
    }
    
    Response:
    {
        "image": "base64_encoded_image",
        "success": true
    }
    """
    try:
        data = request.json
        prompt = data.get('prompt')
        
        if not prompt:
            return jsonify({'error': 'Prompt is required', 'success': False}), 400
        
        # TODO: Implement actual generation logic
        # result = ai_api.generate_from_prompt(prompt)
        
        # For now, return mock response
        return jsonify({
            'success': True,
            'message': 'Generation endpoint ready - implement actual logic',
            'prompt': prompt
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/api/generate/sketch', methods=['POST'])
def generate_from_sketch():
    """
    Generate fashion design from uploaded sketch
    
    Request body:
    {
        "image": "base64_encoded_image"
    }
    
    Response:
    {
        "image": "base64_encoded_image",
        "success": true
    }
    """
    try:
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'Image is required', 'success': False}), 400
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data.split(',')[1])
        image = Image.open(BytesIO(image_bytes))
        
        # TODO: Implement actual sketch-to-design logic
        # result = ai_api.generate_from_sketch(image)
        
        # For now, return mock response
        return jsonify({
            'success': True,
            'message': 'Sketch generation endpoint ready - implement actual logic',
            'image_size': image.size
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/api/customize', methods=['POST'])
def customize_design():
    """
    Customize existing design with style/color modifications
    
    Request body:
    {
        "image": "base64_encoded_image",
        "style": "elegant",
        "colors": ["#FF6B6B", "#4ECDC4"]
    }
    
    Response:
    {
        "image": "base64_encoded_image",
        "success": true
    }
    """
    try:
        data = request.json
        image_data = data.get('image')
        style = data.get('style')
        colors = data.get('colors', [])
        
        if not image_data:
            return jsonify({'error': 'Image is required', 'success': False}), 400
        
        # TODO: Implement actual customization logic
        # result = ai_api.customize_design(image_data, style, colors)
        
        return jsonify({
            'success': True,
            'message': 'Customization endpoint ready - implement actual logic',
            'style': style,
            'colors': colors
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/api/designs', methods=['GET'])
def get_designs():
    """
    Get user's saved designs
    TODO: Implement with database
    """
    return jsonify({
        'designs': [],
        'message': 'Database integration needed'
    })

@app.route('/api/designs', methods=['POST'])
def save_design():
    """
    Save a design to user's collection
    TODO: Implement with database
    """
    data = request.json
    return jsonify({
        'success': True,
        'message': 'Design saved (mock)',
        'id': 'mock_id_123'
    })

@app.route('/api/launch-studio', methods=['POST'])
def launch_studio():
    """
    Launch the Python FashionAI Studio (main.py)
    """
    try:
        import subprocess
        import sys
        
        # Get the absolute path to the project root
        project_root = os.path.dirname(os.path.abspath(__file__))
        main_py_path = os.path.join(project_root, 'src', 'main.py')
        
        # Launch main.py in a separate process with correct working directory
        process = subprocess.Popen(
            [sys.executable, main_py_path],
            cwd=project_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        return jsonify({
            'success': True,
            'message': 'FashionAI Studio launched successfully',
            'pid': process.pid
        })
    except Exception as e:
        import traceback
        return jsonify({
            'success': False,
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500

if __name__ == '__main__':
    print("=" * 50)
    print("  FashionAI Studio API Server")
    print("=" * 50)
    print("\nEndpoints available:")
    print("  GET  /api/health - Health check")
    print("  POST /api/generate/prompt - Generate from text")
    print("  POST /api/generate/sketch - Generate from sketch")
    print("  POST /api/customize - Customize design")
    print("  GET  /api/designs - Get saved designs")
    print("  POST /api/designs - Save design")
    print("  POST /api/launch-studio - Launch Python Studio (main.py)")
    print("\nServer running on http://localhost:5000")
    print("=" * 50)
    print()
    
    app.run(host='0.0.0.0', port=5000, debug=True)
