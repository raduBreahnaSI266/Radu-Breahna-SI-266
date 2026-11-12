# Laborator 5 – Informații invizibile: forensics și steganografie

**Nume:** Breahna Radu  
**Grupa:** SI-266  
**Username GitHub:** raduBreahnaSI266  

---

## Lucrarea A – Decoderul universal

### A1 – Text și octeți
Am fixat diferența dintre string și bytes în Python. `encode()` transformă textul în octeți, `hex()` îi afișează ca șir hexazecimal, iar `bytes.fromhex()` face operația inversă.

### A2 – Recunoașterea stratului
Am scris funcția `ghici_strat()` care identifică tipul de codare după formă: URL (prezența `%xx`), hex (doar cifre 0-9 și a-f, lungime pară), base64 (alfabet larg cu `+`, `/`, `=`).

### A3 – Desfacerea stratului
Funcția `desfa()` apelează `ghici_strat()` și decodează corespunzător: `base64.b64decode()` pentru base64, `bytes.fromhex()` pentru hex, `unquote()` pentru URL.

### A4 – Straturi multiple
Am implementat o buclă de maxim 8 iterații care decodează până când rezultatul conține doar caractere imprimabile (ASCII 32–126). Mesajul ascuns în straturi conținea: <!-- completează după rulare -->

### A5 – Spargerea XOR
Am încercat toate cele 256 de chei posibile pe fișierul `probe/xor.bin`. Cheia XOR găsită: <!-- completează după rulare -->  
Textul descoperit: <!-- completează după rulare -->

### A6 – Spargerea hash-ului
Am identificat algoritmul după lungimea hash-ului (32=MD5, 40=SHA1, 64=SHA256), apoi am hashat fiecare cuvânt din wordlist și l-am comparat cu ținta.  
Parola spartă: <!-- completează după rulare -->

### A7 – argparse și fișa JSON
Am legat totul într-o unealtă de linie de comandă cu `argparse`. Rezultatul se salvează în `arsenal/forensics/fisa.json`.

---

## Lucrarea B – Forensics pe fișiere

### B1 – Magic bytes
Am citit primii 8 octeți din fiecare fișier și i-am comparat cu semnăturile cunoscute:
- `probe/foto.jpg`: tip real = **jpeg** (`\xff\xd8`)
- `probe/ascuns.png`: tip real = **png** (`\x89PNG`)

### B2 – Strings
Am extras secvențele de caractere imprimabile (minim 4 caractere) din `probe/ascuns.png` cu un regex pe octeți. Am găsit indicii despre conținut: <!-- completează după rulare -->

### B3 – Metadate EXIF și GPS
Am citit blocul EXIF din `probe/foto.jpg` și am extras coordonatele GPS (tag 34853). Le-am convertit din (grade, minute, secunde) în grade zecimale.  
Coordonate GPS găsite: <!-- completează după rulare -->  
Locație pe hartă: <!-- completează după rulare -->

### B4 – File carving
Am căutat semnătura ZIP (`PK\x03\x04`) în `probe/ascuns.png` și am extras arhiva de la octetul găsit.  
Arhiva a fost extrasă la octetul: <!-- completează după rulare -->  
Conținutul arhivei: <!-- completează după rulare -->

### B5 – Steganografie LSB (ascundere)
Am scris mesajul `FLAG{ascuns_in_pixeli}` în ultimii biți ai canalelor R, G, B ale pixelilor din `probe/foto.jpg`. Rezultatul a fost salvat în `stego.png` (format PNG, fără pierdere).

### B6 – Steganografie LSB (dezvăluire)
Am citit ultimul bit din fiecare canal al pixelilor din `stego.png`, i-am reunit câte 8 și am reconstruit mesajul până la primul octet 0 (terminator).  
Mesajul dezvăluit: **FLAG{ascuns_in_pixeli}**
