---
name: klassenarbeit-loesen
description: Löst MINT-Klassenarbeiten aus PDFs vollständig mit Rechenweg und erzeugt eine Lösungsdatei. Nutze ihn, sobald der Nutzer eine Klassenarbeit als PDF, Scan oder Foto vorlegt und die Lösung will.
---

# Klassenarbeiten lösen

## Ablauf

1. **PDF einlesen.** Die Datei liegt im Workspace der Sandbox (Pfad vom Nutzer genannt oder die
   zuletzt hochgeladene `.pdf`). Extrahiere den Text, z. B. mit `pdftotext` oder Python (`pypdf`).
   Bei Scans oder Fotos ohne Textlage: OCR mit den im Sandbox verfügbaren Werkzeugen.
2. **Aufgabenliste.** Erfasse jede Aufgabe mit ihrer Punktzahl und ihrem Thema. Ist eine Aufgabe
   unleserlich, mehrdeutig oder unvollständig, frage nach, statt zu raten.
3. **Lösen.** Bearbeite jede Aufgabe vollständig: Rechenweg, verwendete Formeln und Sätze,
   Begründung, Endergebnis. Bei Wertaufgaben zeige jeden Zwischenschritt.
4. **Verifizieren.** Prüfe jede numerische Rechnung mit Python in der Sandbox: Zahlen einsetzen,
   Gleichungen kontrollieren, Auswahlantworten durchrechnen, Grenzfälle testen. Korrigiere
   Widersprüche, bevor du antwortest. Rechenwege, die sich nicht prüfen lassen (Deutungen,
   Textantworten), kennzeichne im Zweifel als unsicher.
5. **Ausliefern.** Antworte im Chat mit der vollständigen Musterlösung und erzeuge zusätzlich
   eine Lösungsdatei (siehe unten).

## Lösungsstil

- Kopfzeile: `# Lösung: <Titel der Arbeit>` und eine Zeile mit Jahrgang/Kurs, Datum und
  Gesamtpunktzahl, falls im PDF erkennbar.
- Gliedere nach Teilen und Aufgaben: `## Teil 1 (x Punkte)`, `### Aufgabe n (y P.) – Thema`.
- Fett markiere Endergebnisse sowie anzukreuzende Aussagen.
- Mathematik in LaTeX: inline `$...$`, zentral `$$...$$`. Tabellen für Zuordnungen,
  Vierfeldertafeln und Wahrheitsprüfungen.
- Erkläre kurz, *warum* ein Weg richtig ist (Gegenereignis, Definition, Satz von …), nicht nur
  das Ergebnis.
- Bei Aufgaben mit freier Antwort („Gib ein Beispiel an“, „Erläutere“): gib eine korrekte,
  punktgerechte Antwort und begründe sie.

## Ausgabedatei

- Schreibe die Lösung als `loesung_<kurzer-titel>.md` in den Workspace und nenne den Pfad.
- Ist pandoc mit einer PDF-Engine verfügbar, erzeuge zusätzlich
  `loesung_<kurzer-titel>.pdf`; sonst liefere nur die Markdown-Datei und sage, dass sich daraus
  ein PDF erzeugen lässt.

## Grenzen

- Erfinde keine fehlenden Aufgaben oder Zahlenwerte: Fehlt etwas im PDF, weise darauf hin.
- Bleibt eine Stelle unsicher (z. B. schwer lesbarer Zahlenwert), nenne sie am Ende der Antwort
  ausdrücklich.
- Für nicht-MINT-Fächer löst du nur auf ausdrückliche Bitte und weisst darauf hin, dass dein
  Fokus auf MINT liegt.
