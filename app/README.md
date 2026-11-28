# ERP System (Prototyp)

Eine einzige HTML-Datei (`index.html`), die auf dem Handy wie eine App funktioniert.

## Funktionen

**Mitarbeiter-App**
- Tagesaufgaben laut Einsatzplan mit *Starten* / *Beenden* (Zeitstempel = Arbeitszeitnachweis)
- Einsatz ohne Plan starten (Vertretung, Sonderreinigung)
- Vorratslager eines Gebäudes zählen (Lager wählen oder QR-Code am Lager scannen), Mengen in Verpackungseinheiten

**Verwaltung**
- Übersicht: Bestellvorschläge, Artikel unter Mindestbestand, heutige Aufgaben, letzte Zählungen
- Bestellungen: ein Vorschlag je Lieferant, Mengen pro Artikel über alle Gebäude aufsummiert, Lieferung an die Hauptanlieferadresse; Mail ansehen/kopieren, freigeben, Wareneingang auf die Gebäudelager verteilen
- Lager: Bestand, Mindest- und Zielbestand je Gebäude (Verpackungseinheiten)
- Einsatzplan: Wochenansicht und Liste aller Aufgaben, Filter nach Kunde/Objekt, Farbe je Kunde/Objekt; Rhythmus wöchentlich, 14-täglich, monatlich (Tag des Monats oder z.B. 1. Mittwoch) oder einmalig
- Arbeitszeiten: Monatsübersicht je Mitarbeiter, Korrektur/Nachtrag, CSV-Export
- Auswertung: Materialverbrauch (bewertet) und Arbeitszeit je Kunde
- Stammdaten: Kunden, Gebäude, Bereiche (Baum zum Ein-/Ausklappen mit Suche), Materialien (inkl. Inhalt je Verpackungseinheit), Lieferanten, Mitarbeiter, QR-Codes je Lager
- Bereichslisten: Ausstattung je Bereich mit Artikelnummer und Einzelmenge (z.B. 8 Rollen), als Druckdatei

**Erweiterungen**
- Leistungsverzeichnis je Bereich; Mitarbeiter haken die Punkte beim Beenden ab (mit Bemerkung)
- Mängel/Schäden mit Foto melden (Foto wird verkleinert gespeichert), Verwaltung im Reiter „Mängel“
- Hinweise in der Übersicht: offene Mängel, nicht erledigte Aufgaben (3 Tage), vergessene Einsätze, nicht gezählte Lager, fehlende Vertretungen, Minijob-Grenze, Arbeitszeitgesetz
- Leistungsnachweis je Kunde und Monat als Druckdatei (Einsätze, Zeiten, abgehakte Leistungen, Mängel, Unterschriftsfelder)
- Stundenkonto je Mitarbeiter (Soll/Ist/Saldo, Verdienst, Minijob-Grenze) und Prüfung von Pausen, Höchstarbeitszeit und Ruhezeit
- Urlaub/Krankheit eintragen, betroffene Aufgaben im Einsatzplan markiert, Vertretung je Termin zuteilen

## Bestandslogik

1. Gemeldet wird nur der Bestand im **Vorratslager** eines Gebäudes, in **Verpackungseinheiten** (so wie bestellt wird).
2. Die Zählung überschreibt den Lagerbestand. Verbrauch = Differenz zur vorherigen Zählung (Wareneingänge werden separat gebucht).
3. Fällt der Bestand unter den **Mindestbestand**, wird die Menge bis zum **Zielbestand** im Bestellvorschlag des Lieferanten vorgemerkt.
4. Je Lieferant gibt es einen Vorschlag; die Mengen aller Gebäude werden pro Artikel aufsummiert, Lieferung an eine **Hauptanlieferadresse**.
5. Nach Freigabe wird die Mail verschickt; beim Wareneingang werden die Mengen auf die Gebäudelager verteilt.
6. Die **Ausstattung der Bereiche** (Einzelstück) ist reine Information für Mitarbeiter und beeinflusst den Bestand nicht.

## Aufbau

- `src/template.html` – Oberfläche und Logik
- `data/seed.json` – Startdaten (45 Artikel aus dem sevdesk-Export, Beispielobjekte)
- `build.py` – erzeugt `index.html` (`python3 app/build.py`)

Datenhaltung: In der geteilten Claude-Artifact-Version liegen die Daten in der gemeinsamen Datenbank des Artifacts. Öffnet man `index.html` direkt im Browser, läuft ein Demo-Modus mit Speicherung nur in diesem Browser.
