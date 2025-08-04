from flask import Flask, request, jsonify
from watson_assistant import get_watson_response
from watson_visual import analyze_image
import json
import os

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load profile
with open('backend/user_data.json') as f:
    user_profile = json.load(f)

@app.route('/')
def home():
    return "Nutrition Assistant running."

@app.route('/text', methods=['POST'])
def text_input():
    data = request.json
    message = data.get("message")
    response = get_watson_response(message)
    return jsonify({"response": response})

@app.route('/image', methods=['POST'])
def image_input():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(path)
    result = analyze_image(path)
    return jsonify({"food_items": result})

@app.route('/profile', methods=['GET'])
def profile():
    return jsonify(user_profile)

@app.route('/profile', methods=['POST'])
def update_profile():
    updates = request.json
    user_profile.update(updates)
    with open('backend/user_data.json', 'w') as f:
        json.dump(user_profile, f)
    return jsonify({"message": "Profile updated."})

if __name__ == '__main__':
    app.run(debug=True)
