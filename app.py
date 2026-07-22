import cv2
import os
import time

from detector import detect_plate
from preprocess import preprocess_plate
from ocr import read_plate, is_valid_plate
from database import create_database, save_log

# Membuat folder output jika belum ada
os.makedirs("output", exist_ok=True)

# Membuat folder logs jika belum ada
os.makedirs("logs", exist_ok=True)

# Membuat database jika belum ada
create_database()

# Menyimpan waktu terakhir setiap plat disimpan
last_detected = {}

# Cooldown penyimpanan (dalam detik)
COOLDOWN = 5

# Statistik sistem
total_detection = 0
valid_detection = 0
ocr_failed = 0


def save_images(plate, gray, tophat, thresh):
    """Menyimpan hasil preprocessing."""

    cv2.imwrite("output/plate.jpg", plate)
    cv2.imwrite("output/gray.jpg", gray)
    cv2.imwrite("output/tophat.jpg", tophat)
    cv2.imwrite("output/threshold.jpg", thresh)


def draw_detection(
    frame,
    x1,
    y1,
    x2,
    y2,
    yolo_conf,
    text,
    ocr_conf,
    status="NO PLATE"
):
    """Menampilkan hasil deteksi."""

    # Bounding Box
    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        2
    )

    # Confidence YOLO di atas plat
    cv2.putText(
        frame,
        f"{yolo_conf:.2f}",
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 0),
        2
    )

    # OCR di bawah plat
    cv2.putText(
        frame,
        text,
        (x1, y2 + 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    # ===== Dashboard =====

    cv2.putText(
        frame,
        "===== SKIBIDI =====",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"YOLO Conf : {yolo_conf:.2f}",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"OCR Result : {text}",
        (20, 95),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"OCR Conf : {ocr_conf:.2f}",
        (20, 125),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Status : {status}",
        (20, 155),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )


def save_detection(text, confidence, last_detected):
    """Menyimpan hasil OCR ke database jika melewati cooldown."""

    current_time = time.time()

    if (
        text not in last_detected
        or current_time - last_detected[text] > COOLDOWN
    ):

        print("Plat :", text)

        save_log(text, confidence)

        last_detected[text] = current_time

        return True

    return False


# Membuka webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera tidak dapat dibuka.")
    exit()

while True:

    # Membaca frame dari webcam
    ret, frame = cap.read()

    if not ret:
        print("Gagal membaca frame.")
        break

    # Jalankan deteksi YOLO
    results = detect_plate(frame)

    # Ambil hasil deteksi pertama
    result = results[0]

    # Default
    text = ""
    ocr_conf = 0
    status = "NO PLATE"

    # Loop semua bounding box
    for box in result.boxes:

        status = "OCR FAILED"
        saved = False

        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])

        plate = frame[y1:y2, x1:x2]

        if plate.size != 0:

            gray, tophat, thresh = preprocess_plate(plate)

            new_text, new_conf = read_plate(gray)

            if (
                new_conf >= 0.50
                and is_valid_plate(new_text)
            ):

                status = "VALID"

                text = new_text
                ocr_conf = new_conf

                saved = save_detection(
                    text,
                    ocr_conf,
                    last_detected
                )

            if saved:
                total_detection += 1
                valid_detection += 1

            cv2.imshow("Plate", plate)
            cv2.imshow("Grayscale", gray)
            cv2.imshow("Top Hat", tophat)
            cv2.imshow("Threshold", thresh)

            save_images(
                plate,
                gray,
                tophat,
                thresh
            )

        draw_detection(
            frame,
            x1,
            y1,
            x2,
            y2,
            conf,
            text,
            ocr_conf,
            status
        )

    cv2.imshow("SKIBIDI - Plate Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()