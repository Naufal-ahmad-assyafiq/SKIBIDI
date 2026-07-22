import os
import sys
import time

# Menambahkan folder root project (SKIBIDI) ke Python path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from flask import (
    Flask,
    render_template,
    Response,
    jsonify
)
import cv2

from detector import detect_plate
from preprocess import preprocess_plate
from ocr import read_plate, is_valid_plate
from database import (
    create_database,
    save_log,
    get_logs
)

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# Membuka webcam
camera = cv2.VideoCapture(0)

create_database()

last_detected = {}

COOLDOWN = 5

detection_info = {
    "plate": "-",
    "yolo_conf": "-",
    "ocr_conf": "-",
    "status": "-"
}


def save_detection(plate, confidence):
    current_time = time.time()

    if (
        plate not in last_detected
        or current_time - last_detected[plate] > COOLDOWN
    ):
        save_log(
            plate,
            confidence
        )

        last_detected[plate] = current_time

        return True

    return False


def process_image(frame):

    detection = {
        "plate": "-",
        "yolo_conf": "-",
        "ocr_conf": "-",
        "status": "NO PLATE"
    }

    results = detect_plate(frame)

    if len(results) == 0:
        return frame, detection

    result = results[0]

    for box in result.boxes:

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        conf = float(box.conf[0])

        detection["yolo_conf"] = f"{conf:.2f}"

        padding = 8

        x1 = max(0, x1 - padding)
        y1 = max(0, y1 - padding)
        x2 = min(frame.shape[1], x2 + padding)
        y2 = min(frame.shape[0], y2 + padding)

        plate = frame[y1:y2, x1:x2]

        text = "-"
        ocr_conf = 0
        status = "OCR FAILED"

        detection["status"] = status

        if plate.size != 0:

            plate = cv2.resize(
                plate,
                None,
                fx=2,
                fy=2,
                interpolation=cv2.INTER_CUBIC
            )

            gray, tophat, thresh = preprocess_plate(plate)

            text, ocr_conf = read_plate(plate)

            if ocr_conf >= 0.50 and is_valid_plate(text):

                status = "VALID"

                save_detection(
                    text,
                    ocr_conf
                )

            else:

                text = "-"

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"{conf:.2f}",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            text,
            (x1, y2 + 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 0, 0),
            2
        )

        if status == "VALID":

            detection["plate"] = text
            detection["ocr_conf"] = f"{ocr_conf:.2f}"
            detection["status"] = status

    return frame, detection


def generate_frames():
    while True:

        success, frame = camera.read()

        if not success:
            break

        frame, result = process_image(frame)

        detection_info.update(result)

        ret, buffer = cv2.imencode(".jpg", frame)

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/detection")
def detection():
    return jsonify(detection_info)


@app.route("/history")
def history():
    logs = get_logs()
    return jsonify(logs)


@app.route("/video")
def video():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    app.run(debug=True)