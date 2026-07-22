import easyocr
import re

reader = easyocr.Reader(['en'], gpu=False)


def clean_plate(text):
    """
    Membersihkan hasil OCR.
    Hanya menyisakan huruf dan angka.
    """

    text = text.upper()

    # Hapus spasi
    text = text.replace(" ", "")

    # Hapus tanda minus
    text = text.replace("-", "")

    # Sisakan A-Z dan 0-9 saja
    text = re.sub(r'[^A-Z0-9]', '', text)

    return text


def read_plate(image):

    results = reader.readtext(
    image,
    allowlist="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
)

    if not results:
        return "", 0

    valid_results = []

    for result in results:

        text = clean_plate(result[1])

        confidence = result[2]

        if is_valid_plate(text):
            valid_results.append((text, confidence))

    if valid_results:

        best = max(valid_results, key=lambda x: x[1])

        return best

    # fallback jika tidak ada yang valid
    best = max(results, key=lambda x: x[2])

    return clean_plate(best[1]), best[2]

def is_valid_plate(text):
    """
    Validasi sederhana format plat Indonesia.

    Contoh:
    B2156TGR
    D1234ABC
    L987XY
    """

    pattern = r'^[A-Z]{1,2}[0-9]{1,4}[A-Z]{1,3}$'

    return bool(re.match(pattern, text))