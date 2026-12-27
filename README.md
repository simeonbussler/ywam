# YWAM DTS Lernplattform

`index.html` im Browser öffnen. Kein Server, keine Installation. Fortschritt und Antworten bleiben im jeweiligen Browser. Auf der Claude-Artifact-Seite wird zusätzlich im Claude-Konto gespeichert, auf der Website nach Anmeldung in Supabase (`supabase/schema.sql`, `src/config.json`). Videos und Podcasts spielen nur auf der Website direkt ab.

Website: https://ywam-tau.vercel.app

Worterklärungen „Definition heute“ und „Wortherkunft“: deutsches Wiktionary, CC BY-SA 4.0 (src/wikt.py).

8 Lektionen, 53 Fragen: Bibelstellen (Schlachter 1951), Kurzzusammenfassung, Videos, Podcasts, Selbsttest. Textstellen lassen sich farbig markieren, Notizen stehen rechts (auf dem Handy über den Knopf „Notizen“).

## Ändern

Inhalte stehen in `src/content.py`, dann `python3 src/build.py index.html`.

## Grenzen

- Die Videos und Podcasts wurden nicht vollständig angehört. Titel, Kanal und Abrufbarkeit wurden am 26.12.2026 geprüft.
- Kurzantworten und Testfragen sind Zusammenfassungen, keine Bibelworte.
- Schlachter 1951: nur nicht-kommerzielle Weitergabe.
