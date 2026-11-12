from PIL import Image


# B5 - Ascunzi un mesaj prin LSB
def ascunde_mesaj(cale_intrare, mesaj, cale_iesire="stego.png"):
    img = Image.open(cale_intrare).convert("RGB")
    px = list(img.getdata())

    mesaj_bytes = mesaj if isinstance(mesaj, bytes) else mesaj.encode()
    # Adaugam un octet 0 ca terminator
    mesaj_bytes += b"\x00"

    biti = "".join(f"{x:08b}" for x in mesaj_bytes)

    if len(biti) > len(px) * 3:
        raise ValueError("Mesajul este prea lung pentru aceasta imagine!")

    px_nou = []
    bit_idx = 0
    for (r, g, b) in px:
        if bit_idx < len(biti):
            r = (r & ~1) | int(biti[bit_idx]); bit_idx += 1
        if bit_idx < len(biti):
            g = (g & ~1) | int(biti[bit_idx]); bit_idx += 1
        if bit_idx < len(biti):
            b = (b & ~1) | int(biti[bit_idx]); bit_idx += 1
        px_nou.append((r, g, b))

    img.putdata(px_nou)
    img.save(cale_iesire)
    print(f"Mesaj ascuns salvat in {cale_iesire}")


# B6 - Dezvalui mesajul inapoi
def dezvalui_mesaj(cale="stego.png"):
    px = list(Image.open(cale).convert("RGB").getdata())

    biti = ""
    for (r, g, b) in px:
        biti += str(r & 1)
        biti += str(g & 1)
        biti += str(b & 1)

    octeti = []
    for i in range(0, len(biti), 8):
        octet = int(biti[i:i+8], 2)
        if octet == 0:
            break
        octeti.append(octet)

    mesaj = bytes(octeti).decode(errors="ignore")
    print(f"Mesaj descoperit: {mesaj}")
    return mesaj


if __name__ == "__main__":
    import os

    mesaj = b"FLAG{ascuns_in_pixeli}"

    if os.path.exists("probe/foto.jpg"):
        ascunde_mesaj("probe/foto.jpg", mesaj, "stego.png")
        dezvalui_mesaj("stego.png")
    else:
        print("Fisierul probe/foto.jpg nu exista. Ruleaza pregateste.py mai intai.")
