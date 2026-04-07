# Sample Inputs and Outputs

## Test Case 1: AI-Generated Synthetic ID (StyleGAN2.png)

**Input:** AI-generated synthetic driver's license using StyleGAN2

**Analysis Report:**
```json
{
  "image_quality": "Good",
  "blur_score": 312.45,
  "edge_analysis": "Normal",
  "metadata_status": "No metadata",
  "ocr_result": "Low text detected",
  "fraud_risk_score": 20,
  "risk_level": "Low Risk (Likely Genuine)",
  "reasoning": {
    "summary": "Analysis identified 2 risk factor(s) contributing to a score of 20/100.",
    "detailed_reasons": [
      "The image has good sharpness and clarity, making it suitable for detailed analysis.",
      "Edge patterns appear normal with no significant irregularities detected.",
      "No EXIF metadata present. This is common in screenshots, AI-generated images, or images that have been stripped of metadata.",
      "Very little readable text extracted. This may indicate: (1) Synthetic/AI-generated image with garbled text, (2) Extremely poor image quality, or (3) A document with mostly graphical elements."
    ],
    "recommendations": [
      "Verify the image source - legitimate camera photos should typically have metadata.",
      "Verify if this is expected for the document type. IDs typically contain significant text."
    ],
    "overall_conclusion": "Document appears genuine based on automated analysis. No significant fraud indicators detected. Standard verification procedures recommended."
  }
}
```

**Key Observations:**
- High visual quality but missing metadata (typical of AI-generated content)
- Low OCR readability - synthetic text often appears realistic but is garbled under analysis
- **Verdict:** Document exhibits characteristics of AI-generated synthetic ID

---

## Test Case 2: Potentially Altered Document (altered1.png)

**Input:** Document with potential digital alterations

**Analysis Report:**
```json
{
  "image_quality": "Good",
  "blur_score": 189.23,
  "edge_analysis": "Possible tampering",
  "metadata_status": "Edited by software: Adobe Photoshop CC 2023",
  "ocr_result": "Text detected",
  "fraud_risk_score": 50,
  "risk_level": "Medium Risk",
  "reasoning": {
    "summary": "Analysis identified 2 risk factor(s) contributing to a score of 50/100.",
    "detailed_reasons": [
      "The image has good sharpness and clarity, making it suitable for detailed analysis.",
      "High edge density detected suggests irregular edge patterns. This could indicate cut-and-paste manipulation, splicing, or synthetic generation artifacts.",
      "EXIF metadata indicates the image was processed with Adobe Photoshop CC 2023. Post-capture editing may indicate tampering.",
      "Readable text content verified through OCR. Text appears to be extractable and likely legitimate."
    ],
    "recommendations": [
      "Manual review recommended: Check for inconsistent shadows, misaligned text, or texture mismatches.",
      "Request the original unedited image or verify the editing was for legitimate purposes (e.g., compression)."
    ],
    "overall_conclusion": "Some suspicious indicators present. While not conclusive evidence of fraud, the document shows anomalies that warrant further investigation. Recommend secondary verification."
  }
}
```

**Key Observations:**
- Document edited with Adobe Photoshop (metadata evidence)
- Edge anomalies suggest manual manipulation (splicing, copy-paste)
- Text is readable, suggesting only partial tampering rather than full fabrication
- **Verdict:** Medium risk - likely altered but based on a genuine document

---

## Test Case 3: Blurry/Tampered Document (Simulated)

**Input:** Low-quality or deliberately blurred document

**Analysis Report:**
```json
{
  "image_quality": "Blurry",
  "blur_score": 45.67,
  "edge_analysis": "Possible tampering",
  "metadata_status": "Edited by software: GIMP 2.10",
  "ocr_result": "Low text detected",
  "fraud_risk_score": 100,
  "risk_level": "High Risk (Suspicious)",
  "reasoning": {
    "summary": "Analysis identified 4 risk factor(s) contributing to a score of 100/100.",
    "detailed_reasons": [
      "The image is blurry (low Laplacian variance), which may indicate poor image quality, motion blur, or intentional obfuscation to hide manipulation artifacts.",
      "High edge density detected suggests irregular edge patterns. This could indicate cut-and-paste manipulation, splicing, or synthetic generation artifacts.",
      "EXIF metadata indicates the image was processed with GIMP 2.10. Post-capture editing may indicate tampering.",
      "Very little readable text extracted. This may indicate: (1) Synthetic/AI-generated image with garbled text, (2) Extremely poor image quality, or (3) A document with mostly graphical elements."
    ],
    "recommendations": [
      "Request a clearer, high-resolution image of the document.",
      "Manual review recommended: Check for inconsistent shadows, misaligned text, or texture mismatches.",
      "Request the original unedited image or verify the editing was for legitimate purposes (e.g., compression).",
      "Verify if this is expected for the document type. IDs typically contain significant text."
    ],
    "overall_conclusion": "Multiple fraud indicators detected. This document exhibits characteristics commonly associated with tampered or synthetic IDs. Strong recommendation for manual verification and additional identity proofing."
  }
}
```

**Key Observations:**
- All fraud indicators present: blur, edge anomalies, software editing, low OCR
- Edited with GIMP (free editing tool commonly used for manipulation)
- Deliberate blur suggests attempt to hide manipulation artifacts
- **Verdict:** High risk - likely fraudulent document

---

## Test Case 4: Clean Genuine Document (Simulated)

**Input:** Legitimate ID document with no tampering

**Analysis Report:**
```json
{
  "image_quality": "Good",
  "blur_score": 245.67,
  "edge_analysis": "Normal",
  "metadata_status": "Normal",
  "ocr_result": "Text detected",
  "fraud_risk_score": 0,
  "risk_level": "Low Risk (Likely Genuine)",
  "reasoning": {
    "summary": "Clean analysis - no risk factors identified.",
    "detailed_reasons": [
      "The image has good sharpness and clarity, making it suitable for detailed analysis.",
      "Edge patterns appear normal with no significant irregularities detected.",
      "EXIF metadata appears normal with no signs of editing software detected.",
      "Readable text content verified through OCR. Text appears to be extractable and likely legitimate."
    ],
    "recommendations": [
      "No specific recommendations - document appears normal."
    ],
    "overall_conclusion": "Document appears genuine based on automated analysis. No significant fraud indicators detected. Standard verification procedures recommended."
  }
}
```

**Key Observations:**
- All checks passed: good quality, normal edges, clean metadata, readable text
- Risk score of 0 indicates clean analysis
- **Verdict:** Low risk - appears to be a genuine document

---

## Detection Methodology Summary

| Detection Method | Purpose | Risk Weight | Rationale |
|-----------------|---------|-------------|-----------|
| Laplacian Variance | Detect blur/quality issues | 30 points | Blur may indicate poor fakes or intentional obfuscation |
| Canny Edge Detection | Find tampering artifacts | 30 points | Edge irregularities suggest cut-paste manipulation |
| EXIF Metadata Analysis | Identify editing software | 20 points | Post-capture editing is a red flag |
| Tesseract OCR | Verify readable content | 20 points | Synthetic images often have garbled/unreadable text |

**Total Possible Score:** 100 points

## Risk Level Interpretations

| Score | Level | Interpretation | Recommended Action |
|-------|-------|----------------|-------------------|
| 0-29 | Low Risk | Document appears genuine | Standard verification |
| 30-59 | Medium Risk | Suspicious indicators present | Secondary verification required |
| 60-100 | High Risk | Likely fraudulent | Manual review + additional proofing |

## Key Insights

1. **AI-Generated Documents:** Often lack metadata and have poor OCR readability despite visual quality
2. **Edited Documents:** Show software traces in metadata and edge irregularities
3. **Poor Quality Fakes:** Exhibit blur, edge issues, and text recognition failures
4. **Genuine Documents:** Typically show consistent edges, natural metadata, and clear OCR results

## Understanding the Reasoning Section

Each analysis now includes a comprehensive reasoning section that explains:

- **Summary:** Quick overview of how many risk factors were detected and the total score
- **Detailed Findings:** Explanation of what each detection method found and what it means
- **Recommendations:** Specific actions to take based on the findings
- **Overall Conclusion:** Final assessment with clear next steps

This reasoning helps users understand not just *what* was detected, but *why* it matters and *what to do* about it.
