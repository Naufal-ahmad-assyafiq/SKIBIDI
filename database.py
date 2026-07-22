import sqlite3
from datetime import datetime


DB_NAME = "logs/vehicle_log.db"


def create_database():
    """
    Membuat database dan tabel jika belum ada.
    """

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicle_logs (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            plate TEXT NOT NULL,

            confidence REAL,

            date TEXT,

            time TEXT

        )
    """)

    conn.commit()
    conn.close()

def save_log(plate, confidence):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    now = datetime.now()

    date = now.strftime("%d-%m-%Y")

    time = now.strftime("%H:%M:%S")

    cursor.execute("""
    INSERT INTO vehicle_logs
    (plate, confidence, date, time)
    VALUES (?, ?, ?, ?)
""", (plate, confidence, date, time))

    conn.commit()

    conn.close()
    
    return True

def get_logs(limit=20):
    """
    Mengambil data deteksi terbaru dari database.
    """

    conn = sqlite3.connect(DB_NAME)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            plate,
            confidence,
            date,
            time
        FROM vehicle_logs
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    return [dict(row) for row in rows]