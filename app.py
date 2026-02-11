"""
Emotion Detection Web Application
Backend: Flask + HuggingFace Transformers + SQLite
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime
import json
from transformers import pipeline
import os

app = Flask(__name__)
CORS(app)

# ============================================================================
# CONFIGURATION
# ============================================================================

DATABASE = 'emotion_history.db'
MODEL_NAME = "j-hartmann/emotion-english-distilroberta-base"

# Emoji mapping for emotions
EMOTION_EMOJIS = {
    'joy': '😊',
    'sadness': '😢',
    'anger': '😠',
    'fear': '😨',
    'surprise': '😲',
    'disgust': '🤢',
    'neutral': '😐'
}

# ============================================================================
# DATABASE SETUP
# ============================================================================

def init_db():
    """Initialize SQLite database with history table"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sentence TEXT NOT NULL,
            emotions TEXT NOT NULL,
            emojis TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# ============================================================================
# LOAD ML MODEL
# ============================================================================

print("[INFO] Loading emotion classification model...")
try:
    classifier = pipeline(
        "text-classification",
        model=MODEL_NAME,
        top_k=None,
        device=-1  # Use CPU, set to 0 for GPU
    )
    print("[SUCCESS] Model loaded successfully!")
except Exception as e:
    print(f"[ERROR] Failed to load model: {e}")
    classifier = None

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_emoji_for_emotion(emotion: str) -> str:
    """Get emoji for a given emotion"""
    return EMOTION_EMOJIS.get(emotion.lower(), '😐')

def analyze_emotion(text: str) -> dict:
    """
    Analyze emotion in text using HuggingFace transformer
    
    Returns:
        dict: {
            'emotions': [{'emotion': str, 'confidence': float, 'emoji': str}, ...],
            'error': str or None
        }
    """
    if not classifier:
        return {'emotions': [], 'error': 'Model not loaded'}
    
    if not text or len(text.strip()) == 0:
        return {'emotions': [], 'error': 'Please enter some text'}
    
    try:
        # Get predictions (top_k=None returns all emotions with scores)
        predictions = classifier(text[:512])  # Limit to 512 chars for model
        
        if not predictions or len(predictions) == 0:
            return {'emotions': [], 'error': 'Could not analyze text'}
        
        # predictions is a list of lists: [[{'label': 'emotion', 'score': 0.95}, ...]]
        emotions_data = []
        
        for pred in predictions[0]:
            emotion = pred['label'].lower()
            confidence = float(pred['score'])
            
            # Filter out very low confidence emotions (< 5%)
            if confidence > 0.05:
                emotions_data.append({
                    'emotion': emotion,
                    'confidence': round(confidence * 100, 1),
                    'emoji': get_emoji_for_emotion(emotion)
                })
        
        # Sort by confidence descending
        emotions_data.sort(key=lambda x: x['confidence'], reverse=True)
        
        return {'emotions': emotions_data, 'error': None}
    
    except Exception as e:
        return {'emotions': [], 'error': f'Error analyzing text: {str(e)}'}

# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.route('/api/analyze', methods=['POST'])
def analyze():
    """
    POST /api/analyze
    
    Request body:
        {
            "text": "I am so happy today!"
        }
    
    Response:
        {
            "success": true,
            "emotions": [
                {"emotion": "joy", "confidence": 95.2, "emoji": "😊"},
                {"emotion": "surprise", "confidence": 3.1, "emoji": "😲"}
            ]
        }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'success': False, 'error': 'No text provided'}), 400
        
        text = data['text'].strip()
        
        if not text:
            return jsonify({'success': False, 'error': 'Text cannot be empty'}), 400
        
        # Analyze emotion
        result = analyze_emotion(text)
        
        if result['error']:
            return jsonify({'success': False, 'error': result['error']}), 400
        
        emotions = result['emotions']
        
        if not emotions:
            return jsonify({'success': False, 'error': 'No emotions detected'}), 400
        
        # Save to history
        try:
            conn = sqlite3.connect(DATABASE)
            c = conn.cursor()
            
            emotions_json = json.dumps([e['emotion'] for e in emotions])
            emojis_json = json.dumps([e['emoji'] for e in emotions])
            
            c.execute('''
                INSERT INTO history (sentence, emotions, emojis)
                VALUES (?, ?, ?)
            ''', (text, emotions_json, emojis_json))
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"[WARNING] Failed to save to history: {e}")
        
        return jsonify({
            'success': True,
            'emotions': emotions
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """
    GET /api/history
    
    Response:
        {
            "success": true,
            "history": [
                {
                    "id": 1,
                    "sentence": "I am so happy today!",
                    "emotions": ["joy", "surprise"],
                    "emojis": ["😊", "😲"],
                    "created_at": "2025-02-10 14:30:45"
                },
                ...
            ]
        }
    """
    try:
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        
        c.execute('SELECT id, sentence, emotions, emojis, created_at FROM history ORDER BY created_at DESC LIMIT 50')
        rows = c.fetchall()
        conn.close()
        
        history = []
        for row in rows:
            history.append({
                'id': row[0],
                'sentence': row[1],
                'emotions': json.loads(row[2]),
                'emojis': json.loads(row[3]),
                'created_at': row[4]
            })
        
        return jsonify({
            'success': True,
            'history': history
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    """
    POST /api/clear-history
    
    Response:
        {
            "success": true,
            "message": "History cleared"
        }
    """
    try:
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute('DELETE FROM history')
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'History cleared successfully'
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': classifier is not None
    }), 200

@app.route('/', methods=['GET'])
def home():
    """Serve the main application"""
    return 'Emotion Detection API is running. Serve index.html from static directory.'

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(e):
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(e):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

# ============================================================================
# RUN APPLICATION
# ============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("EMOTION DETECTION WEB APPLICATION")
    print("=" * 70)
    print(f"[INFO] Starting Flask server on http://localhost:5000")
    print(f"[INFO] Database: {DATABASE}")
    print(f"[INFO] Model: {MODEL_NAME}")
    print("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5000)