from detector import detect_plate
from preprocess import preprocess_plate
from ocr import read_plate, is_valid_plate


class DetectionEngine:

    def __init__(self):
        pass

    def process(self, frame):

        detection = {
            "plate": "-",
            "yolo_conf": 0,
            "ocr_conf": 0,
            "status": "NO PLATE"
        }

        results = detect_plate(frame)

        if not results:
            return frame, detection

        for result in results:

            x1, y1, x2, y2 = result["box"]

            detection["yolo_conf"] = result["confidence"]

            plate = frame[y1:y2, x1:x2]

            if plate.size == 0:
                continue

            gray, _, _ = preprocess_plate(plate)

            text, ocr_conf = read_plate(gray)

            detection["ocr_conf"] = ocr_conf

            if ocr_conf >= 0.50 and is_valid_plate(text):

                detection["plate"] = text
                detection["status"] = "VALID"

            else:

                detection["status"] = "OCR FAILED"

            break

        return frame, detection