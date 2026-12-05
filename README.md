# csepkeref.hu

Budapest-Csepel-Királyerdői Református Egyházközség weboldala.

## Hír felrakása (böngészőből)
1. https://app.pagescms.org → belépés GitHub-fiókkal
2. `kiralyerdo-weboldal` → **Hírek** → **+ Add an entry**
3. Dátum, cím, rövid leírás, plakát feltöltése → **Save**
4. 1–2 perc múlva megjelenik a csepkeref.hu-n.

Régi hír elrejtése: „Megjelenik az oldalon” kikapcsolása.

## Felépítés
- `index.html` – az oldal
- `hirek.json` – hírek (a CMS ezt szerkeszti)
- `kepek/` – feltöltött képek
- Cloudflare Pages: minden push a `main` ágra automatikusan élesedik.
