# ID Fraud Detection Prototype System

This project implements a prototype system to analyze ID document images and estimate fraud risk.

Steps:
1. Image Validation
The system validates uploaded files and accepts only supported image formats (PNG, JPG, JPEG).

2. Image Quality Check
Blur detection is performed using Laplacian variance to ensure the image contains sufficient edge detail.

3. Edge Anomaly Detection
OpenCV edge detection is used to identify irregular edge patterns that may indicate tampering.

4. Metadata Inspection
EXIF metadata is analyzed to check whether the image was edited using external software.

5. OCR Text Detection
Text is extracted using Tesseract OCR to verify that readable ID information exists.

6. Fraud Risk Scoring
The system combines these signals to produce a structured fraud risk report indicating whether the document appears genuine or suspicious.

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