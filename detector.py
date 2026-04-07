import cv2
import numpy as np
import pytesseract
from PIL import Image, ExifTags
import logging
    
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def check_image_quality(image):
    """Detect image blur using Laplacian variance."""
    try:
        if image is None:
            return "Invalid image", 0.0
            
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        variance = cv2.Laplacian(gray, cv2.CV_64F)
        variance_val = variance.var()
        
        if variance_val < 100:
            return "Blurry", round(variance_val, 2)
        else:
            return "Good", round(variance_val, 2)
    except Exception as e:
        logger.error(f"Error in image quality check: {e}")
        return "Error", 0.0

def detect_edge_anomalies(image):
    """Detect edge irregularities using Canny edge detection."""
    try:
        if image is None:
            return "Invalid image"
            
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        
        edge_density = np.sum(edges) / edges.size
        
        if edge_density > 0.2:
            return "Possible tampering"
        else:
            return "Normal"
    except Exception as e:
        logger.error(f"Error in edge detection: {e}")
        return "Error"
    


def check_metadata(filepath):
    """Analyze EXIF metadata for editing software traces."""
    try:
        image = Image.open(filepath)
        exif = image.getexif()
        
        if not exif:
            return "No metadata"
        
        software_tags = ['Software', 'Photoshop', 'Adobe', 'GIMP', 'Paint']
        
        for tag_id in exif:
            tag = ExifTags.TAGS.get(tag_id, tag_id)
            value = str(exif.get(tag_id))
            
            for sw_tag in software_tags:
                if sw_tag.lower() in str(tag).lower() or sw_tag.lower() in value.lower():
                    return f"Edited by software: {value[:50]}"
        
        return "Normal"
    
    except Exception as e:
        logger.error(f"Error in metadata check: {e}")
        return "Metadata unavailable"


def extract_text(filepath):
    """Extract text using Tesseract OCR."""
    try:
        image = cv2.imread(filepath)
        if image is None:
            return "Unable to read image"
            
        text = pytesseract.image_to_string(image)
        text_clean = text.strip()
        
        if len(text_clean) < 20:
            return "Low text detected"
        else:
            return "Text detected"
    except Exception as e:
        logger.error(f"Error in OCR extraction: {e}")
        return "OCR failed"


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


def generate_reasoning(quality, edge, metadata, text, risk_score, risk_level):
    """Generate detailed reasoning and explanations for the fraud analysis report."""
    
    reasons = []
    recommendations = []
    
    # Image Quality Reasoning
    if quality == "Blurry":
        reasons.append("The image is blurry (low Laplacian variance), which may indicate poor image quality, motion blur, or intentional obfuscation to hide manipulation artifacts.")
        recommendations.append("Request a clearer, high-resolution image of the document.")
    elif quality == "Good":
        reasons.append("The image has good sharpness and clarity, making it suitable for detailed analysis.")
    
    # Edge Analysis Reasoning
    if edge == "Possible tampering":
        reasons.append("High edge density detected suggests irregular edge patterns. This could indicate cut-and-paste manipulation, splicing, or synthetic generation artifacts.")
        recommendations.append("Manual review recommended: Check for inconsistent shadows, misaligned text, or texture mismatches.")
    elif edge == "Normal":
        reasons.append("Edge patterns appear normal with no significant irregularities detected.")
    
    # Metadata Reasoning
    if "Edited by software" in metadata:
        software_name = metadata.split(":")[1].strip() if ":" in metadata else "unknown software"
        reasons.append(f"EXIF metadata indicates the image was processed with {software_name}. Post-capture editing may indicate tampering.")
        recommendations.append("Request the original unedited image or verify the editing was for legitimate purposes (e.g., compression).")
    elif metadata == "No metadata":
        reasons.append("No EXIF metadata present. This is common in screenshots, AI-generated images, or images that have been stripped of metadata.")
        recommendations.append("Verify the image source - legitimate camera photos should typically have metadata.")
    elif metadata == "Normal":
        reasons.append("EXIF metadata appears normal with no signs of editing software detected.")
    
    # OCR Reasoning
    if text == "Low text detected":
        reasons.append("Very little readable text extracted. This may indicate: (1) Synthetic/AI-generated image with garbled text, (2) Extremely poor image quality, or (3) A document with mostly graphical elements.")
        recommendations.append("Verify if this is expected for the document type. IDs typically contain significant text.")
    elif text == "Text detected":
        reasons.append("Readable text content verified through OCR. Text appears to be extractable and likely legitimate.")
    elif text == "OCR failed":
        reasons.append("OCR processing failed. This may be due to image corruption or unsupported format.")
        recommendations.append("Try re-uploading the image or use a different format.")
    
    # Overall Conclusion
    if risk_level == "High Risk (Suspicious)":
        conclusion = "Multiple fraud indicators detected. This document exhibits characteristics commonly associated with tampered or synthetic IDs. Strong recommendation for manual verification and additional identity proofing."
    elif risk_level == "Medium Risk":
        conclusion = "Some suspicious indicators present. While not conclusive evidence of fraud, the document shows anomalies that warrant further investigation. Recommend secondary verification."
    else:
        conclusion = "Document appears genuine based on automated analysis. No significant fraud indicators detected. Standard verification procedures recommended."
    
    # Generate summary
    if risk_score == 0:
        summary = "Clean analysis - no risk factors identified."
    else:
        factor_count = sum([1 for x in [quality, edge, metadata, text] if x in ["Blurry", "Possible tampering", "Edited by software", "Low text detected", "OCR failed"]])
        summary = f"Analysis identified {factor_count} risk factor(s) contributing to a score of {risk_score}/100."
    
    return {
        "detailed_reasons": reasons,
        "recommendations": recommendations if recommendations else ["No specific recommendations - document appears normal."],
        "overall_conclusion": conclusion,
        "summary": summary
    }


def analyze_document(filepath):
    """Analyze an ID document image and generate a comprehensive fraud detection report."""
    
    image = cv2.imread(filepath)
    
    if image is None:
        return {
            "error": "Unable to read image file",
            "reasoning": {
                "detailed_reasons": ["Image file could not be loaded. The file may be corrupted or in an unsupported format."],
                "recommendations": ["Please upload a valid PNG, JPG, or JPEG file."],
                "overall_conclusion": "Analysis failed - unable to process document.",
                "summary": "File processing error."
            }
        }
    
    quality, blur_score = check_image_quality(image)
    edge = detect_edge_anomalies(image)
    metadata = check_metadata(filepath)
    text = extract_text(filepath)
    
    risk_score, risk_level = calculate_risk(
        quality, edge, metadata, text
    )
    
    # Generate detailed reasoning
    reasoning = generate_reasoning(quality, edge, metadata, text, risk_score, risk_level)
    
    report = {
        "image_quality": quality,
        "blur_score": float(blur_score),
        "edge_analysis": edge,
        "metadata_status": metadata,
        "ocr_result": text,
        "fraud_risk_score": risk_score,
        "risk_level": risk_level,
        "reasoning": reasoning
    }
    
    return report
