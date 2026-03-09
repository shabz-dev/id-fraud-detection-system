# ID Fraud Detection Prototype System

This project implements a prototype system to analyze ID document images and estimate fraud risk.

Steps:
1. Image quality check using Laplacian variance.
2. Edge anomaly detection using Canny edge detection.
3. Metadata inspection to detect editing software.
4. OCR text extraction using Tesseract.
5. Risk scoring based on detected signals.

The system uses a Flask API and a simple web interface for uploading documents.

## Tech Stack
- Python
- Flask
- OpenCV
- Tesseract OCR

## Run the project

Install the dependencies:

pip install -r requirements.txt

Run the server:

python app.py

Open in browser: http://127.0.0.1:5000