# Schwärmen

Entspannender Pixel-Art-Simulator einer Stare-Murmuration über einem winterlichen Feld mit Pappelreihen – als digitale Grußkarte.

- Live: https://schwaermen.netlify.app
- Link-Generator: https://schwaermen.netlify.app/links.html

## Aufbau
- `site/index.html` – die ganze Karte (Canvas-Renderer, Schwarm, Bäume, Ton), ohne Bibliotheken
- `site/gruesse.txt` – Grüße je Person: `Anrede | Text | Unterschrift`, `//` = Zeilenumbruch, `*` = Standard
- `site/links.html` – erzeugt die Links und den Inhalt für `gruesse.txt`
- `site/_redirects` – leitet `/lieber-max` usw. auf die Karte
- `netlify.toml` – Netlify veröffentlicht nur den Ordner `site/`

## Widmung per Link
`/lieber-max-mustermann` → „Lieber Max Mustermann,“ · doppelter Bindestrich = Bindestrich im Namen (`/liebe-anna--lena`).
