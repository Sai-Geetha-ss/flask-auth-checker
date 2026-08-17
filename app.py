from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/check', methods=['POST'])
def check_image():
    # Get the uploaded file
    file = request.files['image']

    # 👉 Here you will run your AI authenticity detection model
    # For now, let’s just return a dummy result
    result = "Authentic"  # or "AI-generated"

    return jsonify({"status": result})

if __name__ == '__main__':
    app.run(debug=True)
