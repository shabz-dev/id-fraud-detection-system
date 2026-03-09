from flask import Flask, request, jsonify, render_template
import os
from detector import analyze_document

app = Flask(__name__)

uploader_folder = "uploads"
os.makedirs(uploader_folder, exist_ok=True)

allowed_extensions = {"png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions

@app.route("/")
def home():
    return render_template("upload.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]
    
    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid file type. Only PNG, JPG, JPEG allowed"})

    filepath = os.path.join(uploader_folder, file.filename)
    file.save(filepath)

    report = analyze_document(filepath)

    return jsonify(report)


if __name__ == "__main__":
    app.run(debug=True)