# Plakát-sablon (A4, csepkeref.hu stílus)

1. Másold le az `adatok/szeretetdoboz.json`-t új névvel, írd át a mezőket:
   - `kategoria`, `cim`, `alcim` – a bordó fejléc (ez látszik a hírkártyán is)
   - `info` – 1–3 doboz: `ikon` = naptar | ora | hely | info | sziv | doboz
   - `leiras`, `lista_cim`/`lista`, `lista2_cim`/`lista2`, `kiemeles` (lista), `kep` (opcionális), `zaro`
2. Renderelés a repó gyökeréből: `python3 sablon/render.py sablon/adatok/UJ.json`
   → `kepek/UJ.jpg` (web) + `kepek/UJ.pdf` (nyomtatás). Ha nem fér ki, figyelmeztet.
3. Hír: `hirek.json`-ban `kep: kepek/UJ.jpg`, `kep_pozicio: 0%`, `link: kepek/UJ.pdf`.
