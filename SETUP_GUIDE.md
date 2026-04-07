# Setup and Testing Guide

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** Tesseract OCR must be installed separately:
- **Windows:** Download from https://github.com/UB-Mannheim/tesseract/wiki
- **macOS:** `brew install tesseract`
- **Linux:** `sudo apt-get install tesseract-ocr`

### 2. Run the Application

```bash
python app.py
```

The server will start at: `http://127.0.0.1:5000`

### 3. Test the Application

#### Using the Web Interface
1. Open browser and navigate to `http://127.0.0.1:5000`
2. Click "Choose File" and select an ID document image (PNG, JPG, or JPEG)
3. Click "Analyze Document"
4. View the fraud detection report displayed on the page

#### Using Sample Images
Sample images are provided in the `/images` folder:
- `StyleGAN2.png` - AI-generated synthetic ID (test case for fraud detection)
- `altered1.png` - Potentially tampered document

#### Using cURL (Command Line)
```bash
curl -X POST -F "file=@images/StyleGAN2.png" http://127.0.0.1:5000/analyze
```

#### Expected Output Format
```json
{
  "image_quality": "Good",
  "blur_score": 245.67,
  "edge_analysis": "Normal",
  "metadata_status": "Edited by software",
  "ocr_result": "Text detected",
  "fraud_risk_score": 20,
  "risk_level": "Low Risk (Likely Genuine)",
  "reasoning": {
    "summary": "Analysis identified 1 risk factor(s) contributing to a score of 20/100.",
    "detailed_reasons": [
      "The image has good sharpness and clarity...",
      "EXIF metadata indicates the image was processed with..."
    ],
    "recommendations": [
      "Request the original unedited image..."
    ],
    "overall_conclusion": "Document appears genuine based on automated analysis..."
  }
}
```

## Understanding the Risk Score

| Risk Score | Level | Interpretation |
|------------|-------|----------------|
| 0-29 | Low Risk | Document appears genuine |
| 30-59 | Medium Risk | Some suspicious indicators present |
| 60-100 | High Risk | Multiple fraud indicators detected |

## Troubleshooting

- **"Tesseract not found" error:** Ensure Tesseract is installed and in your system PATH
- **"No file uploaded" error:** Check that the file input field has a valid image selected
- **Blurry images rejected:** Ensure the ID document photo is clear and well-lit
