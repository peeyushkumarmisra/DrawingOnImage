"""Detect text in every image in InputImage/ with EasyOCR and save an annotated copy.

Each detection gets a red box with the recognised text in green next to it.
Outputs go to LicenseOutputs/<image name>_overlay.jpg.
"""
import glob
import os

import cv2
import easyocr

INPUT_GLOB = os.path.join("InputImage", "*")
OUTPUT_DIR = "LicenseOutputs"
IMAGE_EXTS = (".jpg", ".jpeg", ".png")


def annotate(img, detections):
    """Draw a box and the recognised text for each EasyOCR detection."""
    for box, text, prob in detections:
        print(f"  {text!r} (confidence {prob:.2f})")
        top_left = tuple(int(v) for v in box[0])
        bottom_right = tuple(int(v) for v in box[2])
        bottom_left = tuple(int(v) for v in box[3])
        cv2.rectangle(img, top_left, bottom_right, (0, 0, 255), 2)  # red (BGR)
        # Put the text above the box, or below it if there is no room above
        if top_left[1] - 10 < 0:
            org = (bottom_left[0], bottom_left[1] + 25)
        else:
            org = (top_left[0], top_left[1] - 10)
        cv2.putText(img, text, org, cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)  # green
    return img


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    reader = easyocr.Reader(["en"])  # load the OCR model once, not per image
    paths = sorted(p for p in glob.glob(INPUT_GLOB) if p.lower().endswith(IMAGE_EXTS))
    for path in paths:
        img = cv2.imread(path)
        if img is None:
            print(f"Skipping unreadable file: {path}")
            continue
        print(path)
        detections = reader.readtext(img)
        name = os.path.splitext(os.path.basename(path))[0]
        cv2.imwrite(os.path.join(OUTPUT_DIR, f"{name}_overlay.jpg"), annotate(img, detections))


if __name__ == "__main__":
    main()
