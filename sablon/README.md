# Plakát-sablon (A4, csepkeref.hu stílus)

Felépítés (fentről lefelé): bordó fejléc (kategória, cím, alcím, nagy ikon) → 2–3 „tény”-kártya
(hol/mikor/mennyi) → számozott lépések → „Mit hozhatsz?” pipás lista → „Kérjük, ne” + tipp → záró mondat →
lábléc (galamb, cím, QR-kód a csepkeref.hu-ra).

Mezők (`adatok/*.json`, minta: `szeretetdoboz.json`) – minden opcionális a `cim`-en kívül:
- `kategoria`, `cim`, `alcim`, `ikon`
- `tenyek`: [{ikon, cim, szoveg}] (max 3)
- `lepesek_cim`, `lepesek`: [{cim, szoveg}] (3 ideális)
- `leiras` (rövid bekezdés, ha kell)
- `igen_cim`, `igen`: [{csoport, elemek: []}] (5 elem fölött 2 hasáb)
- `nem_cim`, `nem`: []
- `tipp`: {cim, szoveg}
- `zaro`
- `tema`: alapból sötét (az oldal stílusa); `"vilagos"` = világos háttér (tintatakarékos nyomtatáshoz)

Ikonok: naptar, ora, hely, info, sziv, doboz, suly, gyertya, zene, gyerek, biblia

Renderelés (repó gyökeréből): `python3 sablon/render.py sablon/adatok/X.json` → `kepek/X.jpg` + `kepek/X.pdf`
(figyelmeztet, ha nem fér ki). Hír: `kep: kepek/X.jpg`, `kep_pozicio: 0%`, `link: kepek/X.pdf`.
