# ID Fraud Detection Prototype System

## Overview

This project implements a prototype system to analyze ID document images and estimate fraud risk using computer vision and OCR techniques. The system is designed to identify common indicators of document tampering, synthetic generation, and manipulation.

## Approach to Fraud Detection

### Core Detection Strategies

1. **Image Quality Analysis**
   - Uses Laplacian variance to detect blur and assess image sharpness
   - Blurry images may indicate poor-quality fakes or intentional obfuscation

2. **Edge Anomaly Detection**
   - Applies Canny edge detection to identify irregular edge patterns
   - High edge density can indicate cut-and-paste manipulation or synthetic generation artifacts

3. **Metadata Inspection**
   - Analyzes EXIF metadata to detect editing software traces
   - Flags images edited with tools like Photoshop, GIMP, etc.

4. **OCR Text Verification**
   - Uses Tesseract OCR to extract and verify readable text content
   - Low text detection may indicate garbled synthetic text or poor-quality images

5. **Risk Scoring Algorithm**
   - Weighted scoring system combining all detection signals
   - Threshold-based classification into Low/Medium/High risk categories

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Web Client    │────▶│   Flask Server   │────▶│  File Upload    │
│  (upload.html)  │     │     (app.py)     │     │   Validation    │
└─────────────────┘     └──────────────────┘     └────────┬────────┘
                                │                        │
                                ▼                        ▼
                       ┌──────────────────┐     ┌─────────────────┐
                       │   JSON Report    │◄────│  Document       │
                       │   Response       │     │  Analyzer       │
                       └──────────────────┘     │  (detector.py)  │
                                                └────────┬────────┘
                                                         │
                    ┌────────────────────────────────────┼────────────────────┐
                    │                                    │                    │
                    ▼                                    ▼                    ▼
           ┌────────────────┐                ┌────────────────┐   ┌────────────────┐
           │ Image Quality  │                │ Edge Detection │   │   Metadata     │
           │   (OpenCV)     │                │   (OpenCV)     │   │   (PIL/Pillow) │
           └────────────────┘                └────────────────┘   └────────────────┘
                    │                                    │                    │
                    └────────────────────────────────────┼────────────────────┘
                                                         │
                                                         ▼
                                                ┌────────────────┐
                                                │   OCR Text     │
                                                │  (Tesseract)   │
                                                └────────────────┘
```

## Tech Stack

- **Python 3.x** - Core programming language
- **Flask** - Web framework for REST API
- **OpenCV** - Computer vision library for image analysis
- **Tesseract OCR** - Optical character recognition engine
- **Pillow (PIL)** - Image processing and metadata extraction
- **NumPy** - Numerical computations

## Project Structure

```
fraud-detection-system/
├── app.py              # Flask application and API endpoints
├── detector.py         # Core fraud detection algorithms
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
├── SETUP_GUIDE.md     # Setup and testing instructions
├── templates/
│   └── upload.html    # Web interface for document upload
├── samples/
│   └── sample_outputs.md  # Sample test cases with expected outputs
├── images/            # Sample test images
│   ├── StyleGAN2.png
│   └── altered1.png
├── uploads/           # Uploaded files storage (created at runtime)
└── venv/              # Virtual environment
```

## Installation and Usage

### Prerequisites

- Python 3.7+
- Tesseract OCR installed on system

### Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the server:**
   ```bash
   python app.py
   ```

3. **Open in browser:**
   ```
   http://127.0.0.1:5000
   ```

For detailed setup and testing instructions, see [SETUP_GUIDE.md](./SETUP_GUIDE.md).

## Sample Test Cases

See [samples/sample_outputs.md](./samples/sample_outputs.md) for:
- Sample input images with expected outputs
- Risk assessment explanations
- Detection methodology insights

## Limitations and Future Improvements

- **Current:** Rule-based detection with fixed thresholds
- **Future:** Machine learning model for adaptive threshold learning
- **Current:** Basic edge density analysis
- **Future:** Deep learning-based tampering detection (e.g., using Error Level Analysis)
- **Current:** Simple OCR text length check
- **Future:** NLP-based text consistency validation