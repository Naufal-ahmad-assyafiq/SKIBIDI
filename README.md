# 🚗 SKIBIDI

A real-time Indonesian vehicle license plate recognition system using YOLOv8, EasyOCR, Flask, and SQLite.

SKIBIDI adalah aplikasi berbasis Python yang mampu mendeteksi plat nomor kendaraan Indonesia secara **real-time** menggunakan webcam. Sistem memanfaatkan model **YOLOv8** untuk mendeteksi lokasi plat nomor, **EasyOCR** untuk membaca karakter pada plat, kemudian menyimpan hasil deteksi ke dalam database **SQLite** dan menampilkannya melalui antarmuka web berbasis **Flask**.

---

## ✨ Features

- Real-time license plate detection using YOLOv8
- Optical Character Recognition (OCR) using EasyOCR
- License plate validation using Regular Expression
- Vehicle detection logs stored in SQLite database
- Web-based dashboard using Flask
- Automatic display of detection history

---

## 🛠️ Technologies Used

- Python 3.x
- Flask
- YOLOv8 (Ultralytics)
- EasyOCR
- OpenCV
- SQLite
- HTML, CSS, JavaScript

---

## 📁 Project Structure

```
SKIBIDI/
│
├── logs/
│   └── vehicle_log.db
│
├── models/
│   └── best.pt
│
├── ui/
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   └── app_web.py
│
├── app.py
├── camera.py
├── database.py
├── detector.py
├── engine.py
├── ocr.py
├── preprocess.py
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Naufal-ahmad-assyafiq/SKIBIDI.git
cd SKIBIDI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Flask application:

```bash
python ui/app_web.py
```

Then open your browser and access:

```
http://127.0.0.1:5000
```

---

## 🔍 Detection Workflow

```
Webcam
      │
      ▼
YOLOv8 Detection
      │
      ▼
Crop License Plate
      │
      ▼
EasyOCR
      │
      ▼
Regex Validation
      │
      ▼
SQLite Database
      │
      ▼
Flask Dashboard
```

---

## 📊 Dataset

The YOLOv8 model was trained using an Indonesian license plate dataset.

The trained model is stored in:

```
models/best.pt
```

---

## 📌 Notes

- Ensure your webcam is connected before running the application.
- The project is designed to recognize Indonesian vehicle license plates.
- Detection accuracy depends on camera quality, lighting conditions, and plate visibility.

---

## 👨‍💻 Author

**Naufal Ahmad Assyafiq**

Universitas Muhammadiyah Malang

Course:
**Computer Graphics & Digital Image Processing**
