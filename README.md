# Klassenarbeit-Löser

Agent (Mistral Agents SDK), der MINT-Klassenarbeiten aus PDFs löst: vollständige
Musterlösung mit Rechenweg im Chat, zusätzlich als Markdown-Datei (und PDF, wenn pandoc
im Sandbox verfügbar ist).

## Nutzung

```bash
uv sync
uv run --env-file .env agents chat klassenarbeit-loeser
```

Dann das PDF der Klassenarbeit in die Session legen. Der Agent liest es, löst jede
Aufgabe, verifiziert Rechnungen per Python und liefert `loesung_<titel>.md`.

## Deployment

```bash
git push
mistral agents deploy
```

Der Agent braucht die Workspace-Rolle `cloud_user` (Sandbox) und einen API-Key mit
Workflows-Zugriff. Beispiel für den erwarteten Lösungsstil: `loesung_ka1_mathematik.pdf`.
