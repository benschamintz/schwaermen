# Schwärmen – Projektbriefing für Claude

Entspannender Pixel-Art-Simulator einer Stare-Murmuration als digitale Grußkarte. Ruhig, organisch, malerisch –
nichts soll wie ein harter Befehl von außen wirken. Bei offenen Punkten vorher kurz nachfragen.

## Technik
- Eine Datei `site/index.html`, Canvas-Pixelrenderer ohne Bibliotheken. Logische Welt ~215 Zeilen, Pixelraster PW×PH
  mit Faktor Q; nur grobe Auflösung (Fein-Modus entfernt). Ziel: iPad Pro und älteres Handy, Touch zuerst.
- Hosting: Netlify-Projekt „schwaermen“, veröffentlicht `site/` (siehe netlify.toml). `_redirects`: `/* /index.html 200`.

## Szene
Tiefe Augenhöhe, Horizont bei 70 % (Hochformat: Weitwinkel, mehr Himmel). Hinten durchgehende Pappelreihe parallel zum
Horizont, vorn 5 einzelne Pappeln, Zaun von vorn links bis hinter die Reihe, Stoppelacker mit Schnee in den Furchen,
ferne Baumgruppen im Nebel. Gedämpfte Malerei-Palette nach Tageszeit (Keyframes), Wolkendecke, Schneefall,
Tag-Nacht-Zyklus. Pappeln als Segmentskelett mit Federn: Wind, Zweige spreizen sich unter der Last der Stare.

## Schwarm (8.000 Boids, 3D mit Perspektive)
Sichtweite 28, 8 Nachbarn, Abstoßung Radius 25/Stärke 0,12, Abstand in Flugrichtung −65 % (Schlieren),
Gleichrichtung 0,065, Zusammenhalt 0,0005, Zug zum Ziel 0,0011 ab 300, Tempo 1,0–1,9, Trägheit max. 0,06/Schritt,
Schreckweitergabe 0,9, sanfte Kraft hält sie im Bild. Lenkkräfte im Wechsel jede 2. Runde.
Rhythmus: Start in den Bäumen; Flug und Rast etwa halb-halb; Landen ist ansteckend (Lust springt auf Nachbarn über,
jeder wählt spontan einen nahen Baum); Aufbruch als Welle von Baum zu Baum; abends setzen sich erst einzelne Trupps,
nachts Schlafplatz in der hinteren Reihe, aufgescheuchte Bäume beruhigen sich nach ~14 s; morgens Aufbruchswelle.

## Falke
Sitzt auf dem 4. Zaunpfahl. Bei Berührung kreist er eigenwillig um den Zeiger (nie stehend), Tippen = Zustoßen.
Über einer Krone scheucht er den Baum sofort auf, Alarm springt auf ±5 Nachbarbäume. Nach 6 s ohne Berührung zurück.

## Ton
Web Audio ohne Dateien: rosa Rauschen in langen Schleifen, Wind in 3 Schichten mit Böen, Schwarmrauschen lauter und
heller bei nahen Vögeln (Stereo), leichter Nachhall. `SOUNDTRACK.src` vorbereitet (Datei neben index.html).

## Grußkarte
Widmung aus dem Link (`/lieber-max`, `--` = Bindestrich; in der Chat-Vorschau `#lieber-max`). Texte in `gruesse.txt`.
Gruß blendet nach 3,5 s am Himmel ein, nach 16 s aus; Briefumschlag oben rechts holt ihn zurück.
Leiste (Uhrzeit, Pause, Ton, Ort) unten hinter einem Pfeil eingeklappt, kein Titel.

## Das Paar
Zwei Silhouetten (Nutzer und seine Freundin) aus `PAAR` (Sprite-Sheet in 46 px, lauflängenkodiert). `paarScale()` rechnet sie beim Aufbau auf die Höhe ihrer
  Standtiefe `PZ` herunter (Körper `PMAN`·Augenhöhe, ≈1,45× Zaunpfahl), Schrittweite skaliert mit.
Kommen ab und zu (erstes Mal nach ~1–2 min, dann alle 3–8 min) von links ins Bild, gehen im Profil, drehen sich um,
stehen lange mit dem Rücken zu uns, schauen zwischendurch hoch, gehen dann nach rechts weiter. Farben aus der Palette.
Zwei Stile (`PSTIL`): 'zeichnung' = im Spiel aus Zeilenprofilen gezeichnet (Mantel, Mütze, Haar, Bauch im Profil),
mit Lichtkante zur Sonne (`gx`,`gs`), Himmelslicht oben, Schatten vom Licht weg, Fußspuren im Schnee, Atemhauch,
Köpfe leicht zum Schwarm gedreht; 'vorlage' = Sprite-Sheet. Gewählt: 'vorlage' (Nutzer), aufgehellt auf Baumdunkel, mit Lichtkante, Schatten,
Fußspuren und Atem; nicht schwarz.

## Orte (Level)
Umschalter „Ort" in der Leiste (`ORTE`, `LV`, gespeichert als `murm-ort`). Schwarm, Falke, Ton, Grußkarte sind gemeinsam;
je Ort ändern sich Gelände (`build`), Bäume (`makeTrees`), Zaun/Pfähle und Sonderdarstellung im `render`.
- 0 Pappelfeld: wie oben beschrieben.
- 1 Kopfweiden am Fluss: Fluss zwischen `zN(x)` und `zFar(x)` als Material 5. Wasser spiegelt den Himmel (Zeile
  `2*PHOR-y`) mit Kräuseln; Bäume, Pfähle und Stare werden an ihrer Standlinie bzw. der Wasserebene gespiegelt.
  Kopfweiden (`T.kind='w'`) als Segmentskelett: kurzer dicker Stamm, Ruten in Rostrot, sind Schlafplatz (Reihe 1).
  Drei Reihen runder Kronen im Nebel dahinter; Nebel `fogA` am Morgen am dichtesten (`hzf`). Falke auf 4. Pfahl im Wasser.
  Kleinerer Schwarm: 1.000 Stare (Pappelfeld 8.000); Schwarmrauschen skaliert mit der Anzahl.
- 2 Hüttendorf im Schnee: Schneefeld mit Altgras-Inseln (`huetteGrund`), 5 Blockhütten als Vierecke ins Raster
  (`quad`: Seitenwand, Front mit Balkenstreifen Material 6, Schneedach Material 1, Fenster Material 7). `ZB` hält ihre
  Tiefe, damit Bäume/Stare dahinter verdeckt werden. Fenster leuchten abends/morgens (`lamp`), Lichtschein im Schnee,
  Kaminrauch. Weiße Birke (`kind 'b'`), kahle Baumreihe als Schlafplatz, Zaun von vorn links.
- 3 Lärchenhang im Tauwetter: gelbgrüne Wiese Material 9 mit Schneeresten (`hangGrund`), blauer Hügelzug Material 8,
  Lärchen (`kind 'l'`) mit hängenden rostbraunen Zweigen, stärkerer Wind, Weidezaun von vorn rechts.
- 4 Dünen im Wind: Sandkamm (`duene`) vor dem Meer (Material 5 ab z 950), Strandhafer, Kiefern (`kind 'k'`) vom
  Seewind gebeugt auf dem Kamm, Sandzaunpfähle, Sandfahnen statt Schnee, Dauerwind schiebt den Schwarm. Am Ende des
  Renders wird alles in Sepia mit Schraffur umgerechnet (Radierung).
Konzepte und Referenzen für weitere Orte: `docs/levels/`, `docs/referenzen/`.

## To-do
1. Weitere Orte aus `docs/levels/`: Feldweg in der Dämmerung, Hügel mit Baumblöcken; Schneefall-Wetter für alle Orte.
   Kopfweiden: Kahn mit Fischer. Hüttendorf: Stare auch auf Dachfirsten landen lassen.
2. Musik aus dem separaten Projekt „Nachklang“; später ggf. Playlist.
3. Grußtexte des Nutzers in `gruesse.txt` einsetzen.

## Arbeitsweise
Kleine Schritte, jede Änderung im Browser prüfen (Screenshots, fps, Konsolenfehler). Persönliche Inhalte kommen vom
Nutzer – nichts erfinden.
