import re
import base64
import hashlib
import argparse
import json
from urllib.parse import unquote


# A1 - Text si octeti
def demo_octeti():
    s = "Salut"
    b = s.encode()
    print(b, b[0])
    print(b.hex())
    print(bytes.fromhex(b.hex()))


# A2 - Recunosti stratul dupa forma
def ghici_strat(s):
    if re.search(r"%[0-9A-Fa-f]{2}", s):
        return "url"
    if re.fullmatch(r"[0-9a-fA-F]+", s) and len(s) % 2 == 0:
        return "hex"
    if re.fullmatch(r"[A-Za-z0-9+/=]+", s):
        return "base64"
    return "necunoscut"


# A3 - Desfaci stratul recunoscut
def desfa(s):
    strat = ghici_strat(s)
    try:
        if strat == "base64":
            return strat, base64.b64decode(s)
        elif strat == "hex":
            return strat, bytes.fromhex(s)
        elif strat == "url":
            return strat, unquote(s).encode()
    except Exception:
        pass
    return "necunoscut", s.encode()


# A4 - Straturi multiple, intr-o bucla
def citibil(b):
    return all(32 <= c < 127 for c in b)


def decodeaza_straturi(val):
    for _ in range(8):
        strat, b = desfa(val)
        if citibil(b):
            print(f"Strat: {strat}, Rezultat: {b.decode()}")
            return strat, b
        val = b.decode(errors="ignore")
    return "necunoscut", val.encode()


# A5 - Spargi un XOR cu cheie de un octet
def sparge_xor(cale="probe/xor.bin"):
    try:
        date = open(cale, "rb").read()
        for k in range(256):
            clar = bytes(b ^ k for b in date)
            if citibil(clar):
                print(f"Cheie XOR: {k}, Text: {clar.decode()}")
                return k, clar.decode()
    except FileNotFoundError:
        print(f"Fisierul {cale} nu a fost gasit. Ruleaza pregateste.py mai intai.")
    return None, None


# A6 - Spargi un hash prin dictionar
def sparge_hash(hash_tinta, wordlist="probe/wordlist.txt"):
    lungime = len(hash_tinta)
    if lungime == 32:
        algo = "md5"
    elif lungime == 40:
        algo = "sha1"
    elif lungime == 64:
        algo = "sha256"
    else:
        print("Algoritm necunoscut")
        return None

    try:
        for cuv in open(wordlist, encoding="latin1"):
            cuv = cuv.strip()
            h = hashlib.new(algo, cuv.encode()).hexdigest()
            if h == hash_tinta:
                print(f"Parola gasita: {cuv} (algoritm: {algo})")
                return cuv
    except FileNotFoundError:
        print(f"Wordlist {wordlist} nu a fost gasit.")
    print("Parola nu a fost gasita in wordlist.")
    return None


# A7 - argparse si fisa JSON
def main():
    p = argparse.ArgumentParser(description="Decoder universal forensics")
    p.add_argument("intrare", help="Sir de decodat sau cale catre fisier")
    p.add_argument("--fisier", action="store_true", help="Trateaza intrarea ca cale de fisier")
    a = p.parse_args()

    if a.fisier:
        with open(a.intrare, "rb") as f:
            continut = f.read()
        val = continut.decode(errors="ignore")
    else:
        val = a.intrare

    strat, rezultat = decodeaza_straturi(val)

    fisa = {
        "intrare": val,
        "strat": strat,
        "rezultat": rezultat.decode(errors="ignore") if isinstance(rezultat, bytes) else str(rezultat)
    }

    with open("arsenal/forensics/fisa.json", "w", encoding="utf-8") as f:
        json.dump(fisa, f, ensure_ascii=False, indent=2)

    print("Fisa salvata in arsenal/forensics/fisa.json")


if __name__ == "__main__":
    main()
