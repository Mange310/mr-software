# Materialmelder (Prototyp)

Eine einzige HTML-Datei (`index.html`), die auf dem Handy wie eine App funktioniert.

## Funktionen

**Mitarbeiter-App**
- Tagesaufgaben laut Einsatzplan mit *Starten* / *Beenden* (Zeitstempel = Arbeitszeitnachweis)
- Einsatz ohne Plan starten (Vertretung, Sonderreinigung)
- Restbestand je Bereich melden (Bereich wählen oder QR-Code scannen); die App zeigt danach, was aus dem Lager aufzufüllen ist

**Verwaltung**
- Übersicht: Bestellvorschläge, Artikel unter Mindestbestand, heutige Aufgaben, letzte Meldungen
- Bestellungen: automatisch erzeugte Vorschläge je Lieferant und Gebäude, Mengen anpassen, Mail ansehen/kopieren, freigeben, Wareneingang buchen
- Lager: Bestand, Mindest- und Zielbestand je Gebäude
- Einsatzplan: Wochenansicht, Aufgaben mit Wochentagen und Mitarbeitern
- Arbeitszeiten: Monatsübersicht je Mitarbeiter, Korrektur/Nachtrag, CSV-Export
- Auswertung: Materialverbrauch (bewertet) und Arbeitszeit je Kunde
- Stammdaten: Kunden, Gebäude, Bereiche (mit Sollbeständen), Materialien, Lieferanten, Mitarbeiter, QR-Codes

## Bestandslogik

1. Jeder Bereich hat je Material einen **Sollbestand**.
2. Der Mitarbeiter meldet den **Restbestand**. Auffüllmenge = Soll − Rest.
3. Die Auffüllmenge wird vom **Lagerbestand des Gebäudes** abgezogen.
4. Fällt der Lagerbestand unter den **Mindestbestand**, entsteht ein **Bestellvorschlag** (Menge bis zum Zielbestand), gebündelt je Lieferant und Gebäude.
5. Nach Freigabe wird die Mail verschickt; beim Wareneingang wird der Bestand erhöht.

## Aufbau

- `src/template.html` – Oberfläche und Logik
- `data/seed.json` – Startdaten (45 Artikel aus dem sevdesk-Export, Beispielobjekte)
- `build.py` – erzeugt `index.html` (`python3 app/build.py`)

Datenhaltung: In der geteilten Claude-Artifact-Version liegen die Daten in der gemeinsamen Datenbank des Artifacts. Öffnet man `index.html` direkt im Browser, läuft ein Demo-Modus mit Speicherung nur in diesem Browser.
