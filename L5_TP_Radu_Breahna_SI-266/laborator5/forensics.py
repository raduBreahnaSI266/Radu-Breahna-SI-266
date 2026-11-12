from PIL import Image
from PIL.ExifTags import TAGS
import re


# B1 - Magic bytes: tipul real, nu extensia
def tip_real(cale):
    cap = open(cale, "rb").read(8)
    if cap[:4] == b"%PDF":
        return "pdf"
    elif cap[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    elif cap[:2] == b"\xff\xd8":
        return "jpeg"
    elif cap[:4] == b"PK\x03\x04":
        return "zip/docx"
    return f"necunoscut: {cap.hex()}"


# B2 - strings: textul citibil dintr-un binar
def extrage_strings(cale, min_len=4):
    date = open(cale, "rb").read()
    rezultate = []
    for m in re.findall(rb"[ -~]{" + str(min_len).encode() + rb",}", date):
        rezultate.append(m.decode())
    return rezultate


# B3 - Metadate EXIF si GPS din poza
def grade_zecimale(val, ref):
    grade, minute, secunde = val
    # grade, minute, secunde pot fi tuple (numarator, numitor)
    def to_float(x):
        if isinstance(x, tuple):
            return x[0] / x[1]
        return float(x)
    rezultat = to_float(grade) + to_float(minute) / 60 + to_float(secunde) / 3600
    if ref in ["S", "W"]:
        rezultat = -rezultat
    return rezultat


def citeste_exif(cale):
    try:
        exif = Image.open(cale)._getexif() or {}
        for id, val in exif.items():
            print(f"{TAGS.get(id, id)} = {val}")

        # Tag GPS = 34853
        gps_info = exif.get(34853)
        if gps_info:
            lat = grade_zecimale(gps_info[2], gps_info[1])
            lon = grade_zecimale(gps_info[4], gps_info[3])
            print(f"\nCoordonate GPS: {lat:.6f}, {lon:.6f}")
            print(f"Google Maps: https://maps.google.com/?q={lat:.6f},{lon:.6f}")
    except Exception as e:
        print(f"Eroare EXIF: {e}")


# B4 - File carving: scoti fisierul ascuns
def extrage_zip(cale, destinatie="gasit.zip"):
    date = open(cale, "rb").read()
    i = date.find(b"PK\x03\x04")
    if i != -1:
        with open(destinatie, "wb") as f:
            f.write(date[i:])
        print(f"Arhiva extrasa de la octetul {i} -> {destinatie}")
        return True
    else:
        print("Nu s-a gasit nicio arhiva ZIP in fisier.")
        return False


if __name__ == "__main__":
    import os

    print("=== B1: Magic bytes ===")
    for f in ["probe/foto.jpg", "probe/ascuns.png"]:
        if os.path.exists(f):
            print(f"{f}: {tip_real(f)}")

    print("\n=== B2: Strings ===")
    if os.path.exists("probe/ascuns.png"):
        for s in extrage_strings("probe/ascuns.png"):
            print(s)

    print("\n=== B3: EXIF si GPS ===")
    if os.path.exists("probe/foto.jpg"):
        citeste_exif("probe/foto.jpg")

    print("\n=== B4: File carving ===")
    if os.path.exists("probe/ascuns.png"):
        extrage_zip("probe/ascuns.png")
