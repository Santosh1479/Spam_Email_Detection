from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from predictor import classify_text

app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/check", methods=["POST"])
def check_message():
    data = request.get_json()
    message = data.get("text", "")
    if not message:
        return jsonify({"error": "No text provided"}), 400
    result = classify_text(message)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
