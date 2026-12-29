# lazy-pharaoh

`lazy-pharaoh.py` startet **pausiert im Modus Walking**. Du kannst zwischen zwei Modi wechseln.

| Modus | Tastenfolge | Haltezeit pro Taste | Pause nach dem Loslassen |
| --- | --- | --- | --- |
| Walking | W → S → W → S … | 40 ms | 20 ms |
| Swirl (Waschen) | A → D → A → D … | 25 ms | 360 ms |

**Wichtig:** Die Tastendrücke landen im gerade aktiven Fenster. Pausiere das Skript, bevor du den Chat öffnest oder in ein anderes Fenster wechselst.

## Einmalig unter Windows einrichten

1. Öffne im Datei-Explorer den Ordner, in dem `lazy-pharaoh.py` liegt. Falls du das Projekt als ZIP-Datei heruntergeladen hast, entpacke sie zuerst über **Alle extrahieren**.
2. Klicke oben in die Adressleiste des Explorers, tippe `powershell` ein und drücke **Enter**. PowerShell öffnet sich direkt im richtigen Ordner.
3. Kopiere den folgenden Befehl in PowerShell und drücke **Enter**, um zu prüfen, ob Python installiert ist.

   ```powershell
   py --version
   ```

   Erscheint eine Versionsnummer wie `Python 3.13.0`, kannst du weitermachen. Falls Windows `py` nicht erkennt, probiere `python --version`. Funktioniert das, verwende in allen weiteren Befehlen `python` statt `py`.

   Funktioniert beides nicht, lade [Python für Windows](https://www.python.org/downloads/windows/) herunter und installiere es. Öffne anschließend PowerShell wie in Schritt 2 erneut und wiederhole den Test.

4. Installiere das Paket `pynput`, mit dem das Skript die Tastatur steuert. Warte, bis du wieder einen Befehl eingeben kannst.

   ```powershell
   py -m pip install pynput
   ```

## Starten und bedienen

1. Öffne PowerShell im Projektordner wie oben beschrieben, falls das Fenster schon geschlossen ist. Starte das Skript mit diesem Befehl.

   ```powershell
   py .\lazy-pharaoh.py
   ```

2. Sobald in PowerShell **Steuerung** und die Tastenkombinationen erscheinen, ist das Skript bereit. Lass das Fenster geöffnet. Du kannst es minimieren.
3. Wechsle ins Spiel. Zum Laufen bleibst du im Modus Walking. Zum Waschen drückst du einmal **Strg + Alt + M**, um Swirl auszuwählen.
4. Halte **Strg** und **Alt** gedrückt, tippe kurz auf **K** und lass alle Tasten los. Damit startest du den gewählten Modus. Dieselbe Kombination pausiert ihn wieder.

| Tastenkombination | Wirkung |
| --- | --- |
| **Strg + Alt + K** | Starten, pausieren oder fortsetzen |
| **Strg + Alt + M** | Zwischen Walking und Swirl wechseln |
| **Strg + Alt + J** / **L** | Swirl-Pause um 1 ms verkürzen / verlängern |
| **Strg + Alt + U** / **I** | Swirl-Haltezeit um 10 ms verkürzen / verlängern |
| **Strg + Alt + X** | Skript vollständig beenden, auch während einer Pause |

**Beim Moduswechsel** lässt das Skript die aktuelle Taste los. Läuft es gerade, beginnt der neue Modus sofort mit W oder A. Ist es pausiert, bleibt es pausiert.

## Den Rhythmus für Swirl finden

Das Skript hält zunächst **A für 25 ms**, lässt los, wartet **360 ms** und hält dann **D für 25 ms**. Zwischen dem Beginn zweier Tastendrücke liegen damit ungefähr 385 ms.

1. Wähle Swirl aus. Halte für alle folgenden Tastenkombinationen **Strg + Alt** gedrückt und tippe die jeweilige Taste kurz an.
2. Ist der Wechsel zu schnell, verlängere die Pause mit **L**. Ist er zu langsam, verkürze sie mit **J**.
3. Falls das Spiel einzelne Tastendrücke übersieht, probiere mit **I** eine längere Haltezeit aus. **U** verkürzt sie wieder.

Du kannst die Zeiten in Swirl auch im pausierten Zustand ändern. Eine Änderung gilt ab der nächsten Haltezeit bzw. Pause. PowerShell zeigt nach jeder Änderung den aktuellen Stand an, zum Beispiel `[Status] GESTARTET | Swirl | Halten: 25 ms | Pause: 361 ms`.

Die Werte bleiben beim Moduswechsel erhalten. Für dauerhafte Änderungen öffne `lazy-pharaoh.py` im Texteditor und ändere oben die Zahlen bei `SWIRL_HOLD_MS` (Haltezeit) und `SWIRL_DELAY_MS` (Pause). Mit `HOLD_STEP_MS` und `DELAY_STEP_MS` legst du fest, um wie viele Millisekunden sich die Werte pro Tastendruck ändern. Speichere die Datei und starte das Skript neu. Eine erneute Installation ist nicht nötig.

## Wenn etwas nicht klappt

- **Zum Ausprobieren ohne Spiel** öffne eine leere Datei im Windows-Editor. Drücke **Strg + Alt + K** und kurz darauf noch einmal dieselbe Kombination. Du solltest eine Folge wie `wswsws` sehen, die nach dem zweiten Tastendruck aufhört.
- **Bei `No module named 'pynput'`** wiederhole Schritt 4. Verwende für Installation und Start denselben Befehl (`py` oder `python`).
- **Bei `can't open file`** prüfe, ob du PowerShell in dem Ordner geöffnet hast, in dem du `lazy-pharaoh.py` siehst.
- **Falls die Tastenkombination zum Beenden nicht reagiert**, wechsle zum PowerShell-Fenster und drücke **Strg + C**.
