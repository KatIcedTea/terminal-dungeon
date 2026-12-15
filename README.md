# 21-Geiger

Projekt zur Vorlesung Programmieren 1 an der HTWG Konstanz: In 3–4 Wochen entwickeln Sie in Einzelarbeit ein eigenes Programm.

| Dokument | Inhalt |
| --- | --- |
| [Überblick (PDF)](00-ueberblick-Programmieren-1-Projekt.pdf) | Folien zur Einführung: Ziele, Programmierkonzepte und Vorgehen |
| [Projektbeschreibung (PDF)](01-projektbeschreibung-programmieren-1.pdf) | Vollständige Aufgabenstellung mit Anforderungen, Abgabe, Bewertung und Projektideen |
| Projekt-Checkliste ([Markdown](02-01-Projekt-Checkliste.md), [PDF](02-02-Projekt-Checkliste.pdf)) | Vorlage zum Ausfüllen: 31 Punkte mit Selbsteinschätzung |
| [Lernweg (Markdown)](LERNWEG.md) | Vorlage für Wocheneinträge, Anforderungen und Abschlussreflexion |
| [KI-Protokoll (Markdown)](KI-PROTOKOLL.md) | Vorlage für übernommene KI-Vorschläge |
| [Beispielprogramm](beispiel/zahlenraten.py) | Zahlenraten: ein ganz einfaches Python-Programm zum Ausprobieren |
| [.gitlab-ci.yml](.gitlab-ci.yml) | Automatische Code-Prüfung auf GitLab ([Erklärung](#automatische-prüfung-auf-gitlab)) |

Dieses README fasst das Wichtigste zusammen. Verbindlich ist die Projektbeschreibung.

## Erste Schritte mit Git in VS Code

So richten Sie Ihr Projekt einmal ein und sichern danach regelmäßig Ihren Stand. Drei Begriffe genügen:

| Begriff | Bedeutung |
| --- | --- |
| **Clone** | Projekt von GitLab auf Ihren Rechner holen (nur einmal) |
| **Commit** | Aktuellen Stand **lokal** auf Ihrem Rechner speichern |
| **Push** | Ihre Commits zu **GitLab** hochladen |

> **Arbeiten Sie immer auf `main`.** Sie brauchen keine weiteren Branches. Links unten in VS Code muss `main` stehen.

Die Menüpunkte sind hier auf Englisch angegeben. In einem deutschsprachigen VS Code heißen sie teilweise anders.

### 1. Einmalig: Git einrichten

Öffnen Sie in VS Code über **Terminal → New Terminal** ein Terminal und prüfen Sie, ob Git installiert ist:

```
git --version
```

Erscheint keine Versionsnummer, installieren Sie Git von [git-scm.com](https://git-scm.com/downloads) und starten Sie VS Code neu. Tragen Sie dann Ihren Namen und Ihre Hochschul-E-Mail-Adresse ein. Beides steht später in jedem Commit:

```
git config --global user.name "Vorname Nachname"
git config --global user.email "ihre-adresse@example.org"
```

### 2. Einmalig: Projekt clonen

Ihr Git-Projekt ist auf GitLab bereits für Sie angelegt. Sie müssen kein eigenes erstellen.

1. Melden Sie sich auf [git.in.htwg-konstanz.de](https://git.in.htwg-konstanz.de) an und öffnen Sie Ihr Projekt.
2. Klicken Sie auf der Projektseite auf **Code** und kopieren Sie die Adresse unter **Clone with HTTPS**.
3. Öffnen Sie in VS Code die Befehlspalette mit `Strg+Umschalt+P` (macOS: `Cmd+Umschalt+P`) und wählen Sie **Git: Clone**.
4. Fügen Sie die Adresse ein, drücken Sie die Eingabetaste und wählen Sie einen Ordner auf Ihrem Rechner.
5. Melden Sie sich an, falls VS Code danach fragt, und klicken Sie zum Schluss auf **Open**.

Kopieren Sie anschließend die [Vorlagen](#diese-dateien-pflegen-sie) und die Datei [.gitlab-ci.yml](.gitlab-ci.yml) in Ihren Projektordner, falls sie dort noch fehlen. Prüfen Sie außerdem, ob es eine Datei `.gitignore` mit dieser Zeile gibt, und legen Sie sie sonst an. Damit landen Python-Zwischendateien nicht im Repository:

```
__pycache__/
```

### 3. In jeder Arbeitssitzung: committen

1. Speichern Sie Ihre Dateien und prüfen Sie, dass Ihr Programm startet.
2. Öffnen Sie links die Ansicht **Source Control** (`Strg+Umschalt+G`, auch auf macOS mit `Ctrl`). Dort sehen Sie alle geänderten Dateien.
3. Klicken Sie neben **Changes** auf **+**, um alle Änderungen auszuwählen.
4. Schreiben Sie in das Textfeld, **was** Sie geändert haben und **warum**.
5. Klicken Sie auf **Commit**.

| Gute Nachricht | Schlechte Nachricht |
| --- | --- |
| `Leerzeilen in der Vokabeldatei überspringen – Absturz bei leerer Zeile behoben` | `fix` |
| `Bestenliste speichern, damit sie den Neustart überlebt` | `update` |

Committen Sie lieber oft und in kleinen Schritten, zum Beispiel immer, wenn eine Funktion läuft.

### 4. Mindestens 1–2 Mal pro Woche: pushen

Commits liegen zunächst nur auf Ihrem Rechner. Erst nach dem Push sind sie auf GitLab gesichert und für andere sichtbar.

1. Klicken Sie in der Ansicht **Source Control** auf **Sync Changes** und bestätigen Sie die Rückfrage. VS Code holt dabei zuerst neue Commits von GitLab und lädt dann Ihre hoch.
2. Öffnen Sie Ihr Projekt auf GitLab und prüfen Sie, ob Ihr letzter Commit dort erscheint.

Pushen Sie auf jeden Fall am Ende der Woche, direkt nach Ihrem Commit `Meilenstein Woche N: …`.

### Automatische Prüfung auf GitLab

Liegt die Datei `.gitlab-ci.yml` in Ihrem Projektordner, prüft GitLab Ihren Python-Code nach jedem Push. Das Ergebnis finden Sie in Ihrem Projekt unter **Build → Pipelines**, die Details mit einem Klick auf den Job `build`:

- **Neue Programmzeilen:** Was ist seit dem letzten Push dazugekommen?
- **Hinweise:** Zum Beispiel ein fehlender Docstring oder eine fehlende Typangabe. Der Job bleibt trotzdem grün.
- **Fehler:** Zum Beispiel ein Syntaxfehler oder ein unbekannter Name. Der Job wird rot: Fehler beheben, committen und erneut pushen.

Die Prüfung führt Ihr Programm nicht aus. Sie ersetzt also nicht Ihre Tests in `tests.py`.

### Ihr Wochenrhythmus

- [ ] In jeder Arbeitssitzung mindestens einmal committen
- [ ] `LERNWEG.md`, `KI-PROTOKOLL.md` und `checkliste.md` aktualisieren
- [ ] Am Ende der Woche `Meilenstein Woche N: …` committen
- [ ] Mindestens 1–2 Mal pushen und auf GitLab nachsehen

### Dasselbe im Terminal

```
git status
git add .
git commit -m "Was und warum"
git push
```

`git status` zeigt vorher, welche Dateien geändert sind.

### Wenn etwas nicht klappt

| Problem | Lösung |
| --- | --- |
| Sie sehen Ihr Projekt auf GitLab nicht | Einmal auf GitLab anmelden und in der Übung melden, falls es weiterhin fehlt |
| VS Code findet Git nicht | Git installieren und VS Code neu starten |
| Commit verlangt `user.name` und `user.email` | Beide Befehle aus Schritt 1 ausführen |
| VS Code öffnet beim Commit eine Datei `COMMIT_EDITMSG` | Die Nachricht fehlte: oben in die Datei schreiben, speichern und die Datei schließen |
| GitLab lehnt Ihr Passwort ab | In den GitLab-Einstellungen unter **Access tokens** ein Token mit dem Recht `write_repository` erstellen und statt des Passworts eingeben. Das Token gehört nie in eine Projektdatei. |
| Statt **Sync Changes** steht dort **Publish Branch** | Darauf klicken: Ihr Projekt war auf GitLab noch leer, und `main` wird zum ersten Mal hochgeladen |
| Push wird mit `protected branch` abgelehnt | Ihnen fehlt das Recht, auf `main` zu pushen: in der Übung melden |
| Push wird abgelehnt (`rejected`, `fetch first`) | Auf GitLab liegen neuere Commits, etwa von einem zweiten Rechner: erst `git pull`, dann erneut pushen |
| Links unten steht nicht `main` | Auf den Namen klicken und `main` auswählen |

Wenn Sie nicht weiterkommen, fragen Sie früh in der Übung oder im Forum. Löschen Sie Ihren Projektordner nicht, denn nicht gepushte Commits wären dann verloren.

## Projektbeschreibung

### Organisation

| | |
| --- | --- |
| **Dauer** | 3–4 Wochen |
| **Arbeitsform** | Einzelarbeit |
| **Start** | Bereitgestelltes Git-Projekt clonen ([Anleitung](#erste-schritte-mit-git-in-vs-code)) |
| **Zwischenstände** | Spätestens am Ende jeder Woche ein oder mehrere Meilenstein-Commits |
| **Abgabe** | Git-Repository (via git.in.htwg-konstanz.de) und/oder via Moodle |
| **Vorstellung** | 5 Minuten Demo + 10 Minuten Fragen in der letzten Woche |

### Projekte zur Auswahl

| Nr. | Projekt | py5 | Darum geht es |
| --- | --- | --- | --- |
| 01 | Vokabeltrainer | – | Vokabeln aus einer Datei abfragen, falsche Wörter öfter wiederholen, Statistik speichern |
| 02 | Reaktions-Klicktrainer | ✓ | Zufällig erscheinende Ziele anklicken, Reaktionszeit messen, Bestenliste |
| 03 | Haushaltsbuch | – | Ausgaben erfassen, nach Kategorie und Monat auswerten, Budgetwarnung |
| 04 | Textanalyse | – | Textdateien analysieren: häufigste Wörter, Satzlänge, Vergleich zweier Texte |
| 05 | Pixel-Art-Editor | ✓ | Auf einem Raster mit der Maus malen, Palette per Tastatur, Bilder speichern und laden |
| 06 | Memory | ✓ | Kartenpaare aufdecken, Züge zählen, drei Schwierigkeitsgrade, Bestenliste |

Eigene Projektideen sind willkommen. Sie müssen vorher abgesprochen werden und dieselben Anforderungen erfüllen.

### Vorgehen

Arbeiten Sie wie bei Snake in den Schritten **Understand – Decompose – Implement – Test – Reflect**. Starten Sie immer mit Stufe S0 und machen Sie Ihr Programm dann schrittweise interaktiver:

| Stufe | Eingabe |
| --- | --- |
| S0 | Werte stehen fest im Code |
| S1 | Eingabe über die Konsole (`input`) |
| S2 | Maus und Tastatur (py5) |
| S3 | Dateien als Eingabe, Zustand bleibt erhalten |

### Anforderungen

- **Struktur:** mehrere Module; Logik ohne py5 und ohne `input`/`print`; Konstanten in `einstellungen.py`
- **Schnittstellen:** Typangaben und Docstring für jede Funktion
- **Tests:** `tests.py` mit mindestens drei Tests pro Logikfunktion, davon mindestens einer für einen Grenzfall
- **Fehlerbehandlung:** kein Absturz bei falschen Eingaben oder fehlerhaften Dateien; `try`/`except` gezielt einsetzen
- **Persistenz:** mindestens eine Datei lesen und mindestens eine schreiben, stets mit `encoding="utf-8"`
- **Erlaubte Mittel:** alles aus der Vorlesung, `random`, `math`, `time`, `os` und py5; keine Klassen. Ausnahmen begründen Sie in `LERNWEG.md`.
- **Git:** mindestens ein Commit pro Arbeitssitzung, insgesamt mindestens 15; am Ende jeder Woche ein Commit `Meilenstein Woche N: …` ([Anleitung](#erste-schritte-mit-git-in-vs-code))
- **Lernweg und KI:** ein Eintrag pro Woche in `LERNWEG.md`; jeder übernommene KI-Vorschlag steht in `KI-PROTOKOLL.md`

> **Code, den Sie nicht erklären können, gehört nicht in Ihr Projekt.**

### Abgabe

Ihr Repository enthält:

1. den Programmcode mit Docstrings
2. `tests.py`, alle Tests laufen mit `ok`
3. Beispieldateien, damit das Programm sofort startet
4. `README.md`: Wie startet man das Programm, was kann es, welche Erweiterungen haben Sie umgesetzt?
5. `LERNWEG.md` mit vier Wocheneinträgen und einer Abschlussreflexion
6. `KI-PROTOKOLL.md`
7. `checkliste.md`, ausgefüllt (siehe [Checkliste](#checkliste))
8. die vollständige Git-Historie

Bewertet werden Funktion, Struktur und Schnittstellen, Tests und Fehlerbehandlung, Persistenz, Lernweg und Vorstellung.

### py5-Projekte starten

Voraussetzungen sind wie bei Snake Python 3.10 bis 3.12 und Java 17 oder neuer. Installieren Sie py5 mit:

```
pip install py5
```

## Checkliste

Die Checkliste zeigt, welche Programmierkonzepte Ihr Projekt umsetzt und wo Sie gerade stehen. Ein Punkt entspricht einem gesetzten Haken bei einem der 31 Punkte.

| Studiengang | Ziel |
| --- | --- |
| **KIB** | mindestens 20 Punkte |
| **GIB** | mindestens 15 Punkte |

### So füllen Sie die Checkliste aus

1. Kopieren Sie [02-01-Projekt-Checkliste.md](02-01-Projekt-Checkliste.md) als `checkliste.md` in Ihr Repository und tragen Sie Name, Projekt und Stand ein.
2. Setzen Sie einen Haken (`[ ]` durch `[x]` ersetzen), sobald Ihr Projekt einen Punkt umsetzt.
3. Kreuzen Sie unter jedem Punkt genau eine Stufe der Selbsteinschätzung an. Diese Kästchen zählen nicht als Punkte.
4. Halten Sie die Datei während des Projekts aktuell.

| Stufe | Selbsteinschätzung | Bedeutung |
| --- | --- | --- |
| 1 | Nur mit KI | Ich übernehme KI-generierten Code, verstehe ihn aber noch nicht vollständig. |
| 2 | Mit Hilfe | Ich bin noch auf Unterlagen, Unterstützung oder KI angewiesen, verstehe den Code aber. |
| 3 | Selbstständig | Ich könnte es auch ohne Hilfe umsetzen. KI nutze ich gezielt und prüfe ihre Vorschläge. |
| 4 | Kann es erklären | Ich kann es anderen erklären und Fehler in KI-generiertem Code erkennen. |

### Themen

| Teil | Thema | Punkte |
| --- | --- | --- |
| A · 01 | Variablen & Datentypen | 3 |
| A · 02 | Funktionen | 5 |
| A · 03 | Ablaufsteuerung | 2 |
| A · 04 | Wiederholungen | 4 |
| A · 05 | Listen & Tupel | 2 |
| A · 06 | Dictionaries | 5 |
| A · 07 | Dateien | 2 |
| A · 08 | Exceptions | 2 |
| B · 1 | Unflexibel | 1 |
| B · 2 | Interaktiv | 3 |
| B · 3 | Persistent | 2 |
| | **Summe** | **31** |

## Diese Dateien pflegen Sie

In Ihrem Repository pflegen Sie vier Markdown-Dateien, und zwar regelmäßig während des Projekts statt erst kurz vor der Abgabe:

| Datei | Inhalt | Wann? | Vorlage |
| --- | --- | --- | --- |
| `README.md` | Wie startet man das Programm, was kann es, welche Erweiterungen haben Sie umgesetzt? | Bei jeder neuen Funktion | – |
| `LERNWEG.md` | Wocheneinträge, Anforderungen, Funktionsliste, Abschlussreflexion | Mindestens einmal pro Woche | [LERNWEG.md](LERNWEG.md) |
| `KI-PROTOKOLL.md` | Prompt, Vorschlag der KI, Ihre Bewertung und Prüfung | Bei jedem übernommenen KI-Vorschlag | [KI-PROTOKOLL.md](KI-PROTOKOLL.md) |
| `checkliste.md` | Haken und Selbsteinschätzung zu den 31 Punkten | Sobald Ihr Projekt einen Punkt umsetzt | [02-01-Projekt-Checkliste.md](02-01-Projekt-Checkliste.md) |

> **Wichtig: Die neuesten Einträge stehen oben.** Fügen Sie in `LERNWEG.md` und `KI-PROTOKOLL.md` jeden neuen Eintrag über den bisherigen ein und versehen Sie ihn mit Datum. So ist der aktuelle Stand sofort sichtbar. Ältere Einträge bleiben unverändert stehen.

Die Reihenfolge sieht zum Beispiel so aus:

```markdown
## Wocheneinträge

### Woche 3 · TT.MM.JJJJ   (neuester Eintrag)

### Woche 2 · TT.MM.JJJJ

### Woche 1 · TT.MM.JJJJ   (ältester Eintrag)
```

## Markdown

`README.md`, `LERNWEG.md`, `KI-PROTOKOLL.md` und `checkliste.md` sind Markdown-Dateien: einfache Textdateien, in denen wenige Zeichen die Formatierung festlegen. GitLab zeigt sie automatisch formatiert an.

### Die wichtigsten Formatierungen

| Sie möchten | Sie schreiben |
| --- | --- |
| Überschrift | `# Titel`, `## Abschnitt`, `### Unterabschnitt` |
| Fett | `**wichtig**` |
| Kursiv | `*betont*` |
| Code im Text | `` `tests.py` `` |
| Aufzählung | `- Punkt` |
| Nummerierte Liste | `1. Erster Schritt` |
| Offene Checkbox | `- [ ] offen` |
| Gesetzte Checkbox | `- [x] erledigt` |
| Link | `[Lernweg](LERNWEG.md)` |
| Bild | `![Startbildschirm](bilder/start.png)` |
| Zitat oder Hinweis | `> Hinweis` |

Mehrzeiligen Code schließen Sie in drei Backticks ein. Mit `python` dahinter wird er farbig dargestellt:

````markdown
```python
def verdopple(zahl: int) -> int:
    """Gibt das Doppelte einer Zahl zurück."""
    return zahl * 2
```
````

### Tipps

- Setzen Sie nach `#`, `-` und `1.` ein Leerzeichen, sonst wird die Formatierung nicht erkannt.
- Trennen Sie Absätze durch eine Leerzeile. Ein einfacher Zeilenumbruch reicht auf GitLab nicht.
- Lassen Sie vor und nach Listen, Tabellen und Codeblöcken eine Leerzeile.
- Rücken Sie Unterpunkte mit vier Leerzeichen ein, wie in der Checkliste.
- Schreiben Sie Dateinamen in Links genau wie im Repository, auch bei Groß- und Kleinschreibung. Leerzeichen im Namen werden zu `%20`.

### Beispiel: Bild einbinden

Legen Sie Bilder, zum Beispiel Bildschirmfotos Ihres Programms, im Ordner `bilder/` ab. Eingebunden werden sie so:

```markdown
![Imperia in Konstanz mit Python-Code](bilder/imperia-python.svg)
```

Das Ergebnis:

![Imperia in Konstanz mit Python-Code](bilder/imperia-python.svg)

- **In den eckigen Klammern** steht eine kurze Bildbeschreibung. Sie erscheint, wenn das Bild nicht geladen werden kann, und wird von Screenreadern vorgelesen.
- **In den runden Klammern** steht der Pfad zum Bild, ausgehend von der Markdown-Datei. Verwenden Sie keine absoluten Pfade wie `C:\Users\…`, denn die funktionieren nur auf Ihrem Rechner.
- **Dateinamen** schreiben Sie am besten klein und ohne Leerzeichen oder Umlaute, zum Beispiel `bilder/startbildschirm.png`.
- **Committen** Sie das Bild zusammen mit der Markdown-Datei, sonst fehlt es auf GitLab.

### Vorschau in VS Code: Markdown Preview Enhanced

Mit der Extension **Markdown Preview Enhanced** sehen Sie Ihr Dokument beim Schreiben formatiert neben dem Text.

**Installation**

1. Öffnen Sie in VS Code die Extensions-Ansicht über das Symbol in der Seitenleiste oder mit `Strg+Umschalt+X` (macOS: `Cmd+Umschalt+X`).
2. Suchen Sie nach `Markdown Preview Enhanced`.
3. Wählen Sie die Extension von **Yiyi Wang** (ID: `shd101wyy.markdown-preview-enhanced`) und klicken Sie auf **Install** bzw. **Installieren**.

Sie finden die Extension auch im [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=shd101wyy.markdown-preview-enhanced).

**Vorschau öffnen**

Öffnen Sie eine `.md`-Datei und klicken Sie in den Text. Dann haben Sie diese Möglichkeiten:

| Aktion | Windows / Linux | macOS |
| --- | --- | --- |
| Vorschau neben dem Text | `Strg+K`, loslassen, dann `V` | `Cmd+K`, loslassen, dann `V` |
| Vorschau im eigenen Tab | `Strg+Umschalt+V` | `Cmd+Umschalt+V` |

Alternativ öffnen Sie mit `Strg+Umschalt+P` (macOS: `Cmd+Umschalt+P`) die Befehlspalette und suchen nach `Markdown Preview Enhanced`. Die Vorschau aktualisiert sich, während Sie schreiben.
