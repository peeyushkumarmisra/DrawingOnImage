# OCR Text Overlay with EasyOCR

Reads every image in `InputImage/` (US licence plates and test images), detects text with **EasyOCR**, and saves an annotated copy with a red box around each detection and the recognised text in green next to it.

![Expected output style](Partial_Output.png)

## Run
```bash
pip install -r requirements.txt
python License.py      # annotated images are written to LicenseOutputs/
```

The OCR model is loaded once and reused for all images; images with no detected text are saved unchanged.

**Stack:** Python · EasyOCR · OpenCV
