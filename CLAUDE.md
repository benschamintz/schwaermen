# Schwärmen – Projektbriefing für Claude

Entspannender Pixel-Art-Simulator einer Stare-Murmuration als digitale Grußkarte. Ruhig, organisch, malerisch –
nichts soll wie ein harter Befehl von außen wirken. Bei offenen Punkten vorher kurz nachfragen.

## Technik
- Eine Datei `site/index.html`, Canvas-Pixelrenderer ohne Bibliotheken. Logische Welt ~215 Zeilen, Pixelraster PW×PH
  mit Faktor Q; nur grobe Auflösung (Fein-Modus entfernt). Ziel: iPad Pro und älteres Handy, Touch zuerst.
- Hosting: Netlify-Projekt „schwaermen“, mit GitHub `benschamintz/schwaermen` verbunden: jeder Push auf `main`
  geht automatisch online. Veröffentlicht `site/` (siehe netlify.toml). Änderungen über Branch + Pull Request. `_redirects`: `/* /index.html 200`.

## Szene
Tiefe Augenhöhe, Horizont bei 70 % (Hochformat: Weitwinkel, mehr Himmel). Hinten durchgehende Pappelreihe parallel zum
Horizont, vorn 5 einzelne Pappeln, Zaun von vorn links bis hinter die Reihe, Stoppelacker mit Schnee in den Furchen,
ferne Baumgruppen im Nebel. Wolkenbild je Ort anders (Versatz im Rauschen nach `LV`). Gedämpfte Malerei-Palette nach Tageszeit (Keyframes), Wolkendecke, Schneefall,
Tag-Nacht-Zyklus. Die Uhr beginnt beim Laden um 7:12 und läuft über Ortswechsel weiter. Pappeln als Segmentskelett mit Federn: Wind, Zweige spreizen sich unter der Last der Stare.

## Schwarm (Boids, 3D mit Perspektive)
Sichtweite 28, 8 Nachbarn, Abstoßung Radius 25/Stärke 0,12, Abstand in Flugrichtung −65 % (Schlieren),
Gleichrichtung 0,065, Zusammenhalt 0,0005, Zug zum Ziel 0,0011 ab 300, Tempo 1,0–1,9, Trägheit max. 0,06/Schritt,
Schreckweitergabe 0,9, sanfte Kraft hält sie im Bild. Lenkkräfte im Wechsel jede 2. Runde.
Anzahl je Ort `POP` (von–bis): Pappelfeld 1.000–8.000, Kopfweiden 100–1.000, Hüttendorf 600–1.800,
Tannenhang 1.000–7.000, Spiegelwasser 1.000–5.000, Schneefluss 500–3.000, Gertenweg 300–2.000, Baumblöcke 2.000–6.000. Start mit wenigen Staren in den Bäumen (5 % der Untergrenze); `popStep` lässt den Zielwert
langsam schwanken (Mittel eher oben); fehlen Vögel, zieht alle 3–8 s ein Trupp als lockeres, langes Band von der
Seite herein (kein Klumpen; jeder Vogel startet in seiner Tiefe außerhalb des Bildrands); sind es zu viele, zieht ein zusammenhängender
Trupp (`LEAVE`) aus dem Bild. Abwesende Stare haben Zustand 3. Nachts kein Kommen und Gehen.
Zugvögel (`zug`): tagsüber alle 1,5–4 min ein Keil aus 9–24 Vögeln weit hinten, nur über Himmelspixeln.
Rhythmus: Start in den Bäumen; Flug und Rast etwa halb-halb; Landen ist ansteckend (Lust springt auf Nachbarn über,
jeder wählt spontan einen nahen Baum, volle Bäume sind weniger attraktiv: `T.cnt` gegen Zahl der Sitzplätze); Aufbruch als Welle von Baum zu Baum; abends setzen sich erst einzelne Trupps,
nachts Schlafplatz in der hinteren Reihe, aufgescheuchte Bäume beruhigen sich nach ~14 s; morgens Aufbruchswelle.

## Falke
Sitzt auf dem 4. Zaunpfahl (`PERCH`; Hüttendorf: auf einem Schornstein). Bei Berührung kreist er eigenwillig um den Zeiger (nie stehend), Tippen = Zustoßen.
Scheu der Stare: Radius 115 (+70 beim Zustoßen), Kraft bis 2,6, fliehende Stare lenken bis 0,3 je Schritt.
Über einer Krone scheucht er den Baum sofort auf, Alarm springt auf ±5 Nachbarbäume. Nach 6 s ohne Berührung zurück.

## Ton
iOS: Ton wird erst bei echtem Antippen (click/touchend) freigegeben; `unlockAudio` setzt `navigator.audioSession` auf
Wiedergabe und spielt ein stummes `<audio>`, damit der Stumm-Schalter Web Audio nicht stummschaltet.
Web Audio ohne Dateien: rosa Rauschen in langen Schleifen, Wind in 3 Schichten mit Böen, Schwarmrauschen lauter und
heller bei nahen Vögeln (Stereo), leichter Nachhall. `SOUNDTRACK.src` vorbereitet (Datei neben index.html).

## Grußkarte
Widmung aus dem Link (`/lieber-max`, `--` = Bindestrich; in der Chat-Vorschau `#lieber-max`). Texte in `gruesse.txt`.
Gruß blendet nach 3,5 s am Himmel ein, nach 10 s aus; Briefumschlag oben rechts holt ihn zurück.
Anrede mit / davor in `gruesse.txt` = nur Link ohne Überschrift: `/weihnachten` (euch) und `/weihnachten-dir` (dir), Unterschrift „Mareike und Benjamin“.
Leiste (Ortsname mittig als Text, Uhrzeit, Tageszeit, Ton, Knopf „weiter laufen“) unten hinter einem Pfeil, startet
immer eingeklappt; kein Pause-Knopf, kein Titel. Auf Gruß-Seiten zusätzlich ein kleiner Knopf „weiter laufen“ unten rechts (`#weiter`), immer sichtbar.

## Das Paar
Zwei Figuren (Nutzer und seine Freundin) aus dem farbigen Sprite-Sheet `PAAR` (46 px hoch, Palette `PAAR_PAL` mit 14
Farben, lauflängenkodiert). `paarScale()` rechnet sie beim Aufbau auf die Höhe ihrer Standtiefe `PZ` herunter (Körper
`PMAN`·`UNIT`, ≈1,45× Zaunpfahl). Zeilen: gehen, umdrehen, stehen/anlehnen, zeigen, weitergehen.
Gehbilder (6) mit echten Schrittstellungen aus der Vorlage, 0,11 s je Bild (Gehtempo unverändert); `paarScale` nimmt das mittlere Pixel
jeder Zelle (keine Mehrheitswahl), damit Beinlücken erhalten bleiben. Keine prozedural bewegten Beine („Gummibeine“).
Ablauf je Szene: 2–5 s nach dem Aufbau kommen sie von links, drehen sich um, lehnen sich aneinander, er zeigt ab und zu
nach oben, sie warten. Erst wenn „weiter laufen“ gedrückt wird (`paarLeave`), drehen sie sich um und gehen zügig zum
näheren Rand (Kopfweiden: immer links, gespiegelt, nicht übers Wasser; Standplatz wird auf das Ufer begrenzt); sind sie draußen, wechselt der Ort (`wechsle`).
Licht: Farben mit der Helligkeit des Schneelichts, Hauch Himmelsfarbe, schwache Lichtkante zur Sonne, Schatten, Fußspuren, Atem.
Sie werden zuletzt gezeichnet und verdecken auch den Falken.
Zentralperspektive (`ZENTRAL_LV`, Gertenweg): sie kommen von hinter dem Betrachter groß und unten angeschnitten auf den Weg
(Rückenansicht aus der Steh-Zeile, leichtes Wippen statt Beinen, Tiefe `paar.d`), stehen, zeigen; beim Ortswechsel gehen
sie ein Stück den Weg hinein, bis die Füße fast ins Bild kämen (`dEnd`), dann wechselt der Ort.

## Orte (Level)
Knopf „weiter laufen“ in der Leiste (`ORTE`, `LV`, gespeichert als `murm-ort`). Schwarm, Falke, Ton, Grußkarte sind gemeinsam;
je Ort eigener Horizont (`ORT_GF`, Bodenanteil) und Brennweite (`ORT_F`, kleiner = mehr Tiefe); Größen in
festen Welteinheiten (`UNIT` = Augenhöhe Pappelfeld). Je Ort ändern sich Gelände (`build`), Bäume (`makeTrees`), Zaun/Pfähle und Sonderdarstellung im `render`.
- 0 Pappelfeld: wie oben beschrieben.
- 1 Kopfweiden am Fluss (Horizont höher, F 160): Fluss als S-Kurve von vorn rechts nach hinten (`rivC(z)`, `rivW(z)`),
  Material 5; Weidenreihe am linken Ufer läuft in die Tiefe. Wasser spiegelt den Himmel (Zeile
  `2*PHOR-y`) mit Kräuseln; Bäume, Pfähle und Stare werden an ihrer Standlinie bzw. der Wasserebene gespiegelt.
  Kopfweiden (`T.kind='w'`) als Segmentskelett: geneigter dicker Stamm, knorriger Kopf aus 3–5 Stummeln, daraus
  gekrümmte Ruten sehr unterschiedlicher Länge (lange hängen leicht), Rostrot; Schlafplatz (Reihe 1).
  Drei Reihen runder Kronen im Nebel dahinter; Nebel `fogA` am Morgen am dichtesten (`hzf`). Falke auf 4. Pfahl im Wasser.
- 2 Hüttendorf im Schnee (Horizont bei 50 %, F 165): Hütten laufen vom linken Vordergrund diagonal in die Tiefe; Schneefeld mit Altgras-Inseln (`huetteGrund`), 5 Blockhütten als Vierecke ins Raster
  (`quad`: Seitenwand, Front mit Balkenstreifen Material 6, Schneedach Material 1, Fenster Material 7). `ZB` hält ihre
  Tiefe, damit Bäume/Stare dahinter verdeckt werden. Fenster leuchten abends/morgens (`lamp`), Lichtschein im Schnee,
  Kaminrauch. Birken (`kind 'b'`) und kahle Bäume zwischen den Hütten, kahle Baumreihe als Schlafplatz, kein Zaun.
  Alte Stromleitung quer durchs Dorf (z 120): Holzmasten (`kind 'p'`) mit Querträger, je zwei durchhängende Drähte als
  Segmentkette zum nächsten Mast (`T.span`, `T.nextP`); nach der Vorwärtskinematik wird jedes Drahtende auf den Querträger
  des nächsten Masts gezogen, sitzende Stare lassen den Draht in der Mitte langsam tiefer hängen (`w.sag`), kein Federn; Stare landen auf den Drähten (`crowns` gibt Ziele entlang des Felds).
- 3 Tannenhang (früher Lärchenhang) im Tauwetter: Wiesenhang (`HILL`, Kammlinie je Spalte) steigt nach links, rechts blauer
  Hügelzug Material 8; Wiese Material 9 mit Schneeresten, kleine Büsche. Statt verstreuter Bäume eine einzige hohe, dichte
  Tannengruppe auf dem Hang (18 hohe, schlanke Fichten `kind 'f'`, `T.fw` schmale Äste, Kronenmasse, `T.tk` langsames, ruhiges Wiegen
  des Stamms im Wind); dort landen und schlafen die Stare. Stärkerer Wind, Zaun vorn rechts.
- 4 Spiegelwasser (Horizont hoch, F 160): stiller, breiter Fluss mit Spiegelung; links vorn Schneeböschung mit Schilfsaum,
  rechts Uferkeil, darauf eine Baumreihe (`kind 'r'`: hoher kahler Stamm, kleine Krone oben) von vorn rechts tief nach links;
  runde Dunstbäume links am fernen Ufer; Pfähle im Wasser (Falke). Paar auf der linken Böschung, geht nach links.
- 5 Schneefluss (F 150): Fluss mit Eisschollen (Vielecke `SF_W`/`SF_I` in Szenenanteilen, dunkle Schollenkante), blaugraue
  Hügel, dunkler Bergrücken rechts, Nadelwald in der Mitte; Schneehang rechts mit Streifen aus rosa Altgras (Material 10),
  Fichten (`kind 'f'`, Etagen hängender Äste). Dauerschneefall. Paar kommt von rechts über den Hang und geht dorthin zurück.
- 6 Gertenweg (F 170): Feldweg mit Fluchtpunkt, Schneespuren und dunklem Mittelstreifen; links dunkle Scheune im Gegenlicht
  (`GW_B`, Material 6), rechts Heideland (Material 12) mit Schneeresten und Büschen; leuchtend orange Gerten (`kind 'o'`) vorn,
  Zaun rechts am Weg. Paar steht auf dem Weg.
- 7 Baumblöcke im Spätherbst (F 200): drei gestaffelte Hügelzüge (Material 13) mit hellem Kamm, Wiesenschwung rechts (14),
  Buschinseln; Baumblöcke aus dicht stehenden Laubsäulen (`kind 'k'`, links bereifte Lichtkanten, hintere Blöcke im Dunst),
  Hecke, Scheune mit Reifdach, Feldweg mit Zaun quer, Raureif auf der Wiese.
Kronenmasse (`T.mass` {r,d,k,h,c0,c1}): gerasterte Laubwolke um die Äste, Licht zur Sonnenseite, mit Spiegelbild; nur wo
die Komposition Volumen braucht (Spiegelwasser-Baumreihe, Kopfweiden). Gerten, Fichten, Pappeln bleiben Linienbäume.
Neue Orte rechnen Bildlagen über `scrW(u,v)` (Anteil Bildbreite, Anteil Szenenhöhe → Welt) und `inPoly`. Spiegelung bei
`REFL_LV`. Zusätzliche Materialien `MATX` (10–14). Schneefall: alte Orte zeitweise, Schneefluss dauernd, übrige neue Orte nie.
Verworfen: Dünen. Konzepte und Referenzen für weitere Orte: `docs/levels/`, `docs/referenzen/`;
Designtests des Nutzers (andere KI) als Vorlage: `docs/referenzen/designtests/`.
Skizzen zu den Orten 4–7: `docs/levels/skizzen.md` (Skripte `tools/skizzen/`).

## To-do
1. Weitere Orte aus `docs/levels/` nach Wunsch.
   Kopfweiden: Kahn mit Fischer. Hüttendorf: Stare auch auf Dachfirsten landen lassen.
2. Musik aus dem separaten Projekt „Nachklang“; später ggf. Playlist.
3. Grußtexte des Nutzers in `gruesse.txt` einsetzen.

## Arbeitsweise
Kleine Schritte, jede Änderung im Browser prüfen (Screenshots, fps, Konsolenfehler). Persönliche Inhalte kommen vom
Nutzer – nichts erfinden.
