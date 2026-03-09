import cv2
import numpy as np
import pytesseract
from PIL import Image,ExifTags

def check_image_quality(image):
   gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
   variance = cv2.Laplacian(gray, cv2.CV_64F) 
   if variance.var() < 100:
      return "Blurry",variance.var()
   else:
      return "Good",variance.var() 

def detect_edge_anomalies(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    edge_density = np.sum(edges) / edges.size

    if edge_density > 0.2:
        return "Possible tampering"
    else:
        return "Normal"
    


def check_metadata(filepath):
    try:
        image = Image.open(filepath)
        exif = image.getexif()

        if not exif:
            return "No metadata"

        for tag_id in exif:
            tag = ExifTags.TAGS.get(tag_id, tag_id)
            value = exif.get(tag_id)

            if "Software" in str(tag):
                return "Edited by software"

        return "Normal"

    except:
        return "Metadata unavailable"


def extract_text(filepath):
    image = cv2.imread(filepath)
    text = pytesseract.image_to_string(image)

    if len(text) < 20:
        return "Low text detected"
    else:
        return "Text detected"


def calculate_risk(quality, edge, metadata, text):
    score = 0

    if quality == "Blurry":
        score += 30

    if edge == "Possible tampering":
        score += 30

    if metadata == "Edited by software":
        score += 20

    if text == "Low text detected":
        score += 20

    if score < 30:
        level = "Low Risk (Likely Genuine)"
    elif score < 60:
        level = "Medium Risk"
    else:
        level = "High Risk (Suspicious)"

    return score, level


def analyze_document(filepath):

    image = cv2.imread(filepath)

    quality, blur_score = check_image_quality(image)
    edge = detect_edge_anomalies(image)
    metadata = check_metadata(filepath)
    text = extract_text(filepath)

    risk_score, risk_level = calculate_risk(
        quality, edge, metadata, text
    )

    report = {
        "image_quality": quality,
        "blur_score": float(blur_score),
        "edge_analysis": edge,
        "metadata_status": metadata,
        "ocr_result": text,
        "fraud_risk_score": risk_score,
        "risk_level": risk_level
    }

    return report
