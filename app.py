from flask import Flask, request, jsonify, render_template
import os
from detector import analyze_document

app = Flask(__name__)

uploader_folder = "uploads"
os.makedirs(uploader_folder, exist_ok=True)

@app.route("/")
def home():
    return render_template("upload.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]

    filepath = os.path.join(uploader_folder, file.filename)
    file.save(filepath)

    report = analyze_document(filepath)

    return jsonify(report)


if __name__ == "__main__":
    app.run(debug=True)