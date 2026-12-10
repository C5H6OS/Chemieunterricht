# Chemieunterricht – Materialportal und Lernangebote

## Einmalige Einrichtung (empfohlen: GitHub Desktop)
1. ZIP `Chemieportal_GitHub.zip` entpacken. Es enthält die komplette Repository-Struktur inklusive `.github` und `.gitignore`.
2. Auf github.com ein öffentliches Repository `chemieunterricht` mit README erstellen und mit GitHub Desktop klonen (File → Clone repository). GitHub Desktop: https://desktop.github.com/.
3. Den **Inhalt** des entpackten Ordners in den lokalen Repository-Ordner kopieren, inklusive `.github`. Die vorhandene README darf ersetzt werden. In GitHub Desktop Commit to main, danach Push origin. Nicht das ZIP selbst hochladen.
4. Auf GitHub im Repository: Settings → Pages → Build and deployment → Source: **GitHub Actions** (nicht Deploy from a branch). Unter Actions den Workflow „Chemieportal veröffentlichen“ ggf. über Run workflow erneut starten. Sobald erfolgreich, zeigt Settings → Pages die öffentliche URL an. Falls der Branch nicht `main` heißt, muss der Workflow entsprechend angepasst werden.
5. Öffentliches Repository bedeutet öffentlich zugängliche Inhalte (auch nicht verlinkte Dateien und die Git-Historie). Keine Schülerdaten, vertraulichen Unterlagen oder Materialien ohne entsprechende Rechte hochladen. Impressum/Datenschutz und notwendige Nutzungsrechte vor öffentlicher Freigabe prüfen.

## Neues Projekt veröffentlichen
Auf der Website „Verwaltung“ öffnen. Alternativ die lokale admin.html öffnen (funktioniert auch offline). Projektart, Titel, Beschreibung und Schlagwort eingeben. Dateien hinzufügen und Projektpaket herunterladen. Das ZIP enthält den Ordner `materialien/<name>/` oder `apps/<name>/`. ZIP **entpacken** und den Projektordner in den entsprechenden Ordner des geklonten Repositorys kopieren. Commit und Push in GitHub Desktop. Die GitHub Action erstellt automatisch die aktuelle Übersicht und Material-Unterseiten. Keine HTML-Bearbeitung nötig.

## Ein Projekt aktualisieren / löschen
Im Editor „Bestehenden Projektordner laden“ wählen und den Projektordner aus der lokalen Repository-Kopie auswählen. So werden Metadaten UND vorhandene Dateien geladen. Dateien hinzufügen/entfernen und ZIP exportieren. Den alten Projektordner vollständig durch den neuen ersetzen (nicht nur zusammenführen). Commit und Push. Den Ordnernamen beibehalten, wenn der Link gleich bleiben soll. Zum Löschen den Projektordner im Repository entfernen und committen/pushen. Die öffentliche Git-Historie kann ältere Dateien weiterhin enthalten.

## Interaktive Lernanwendungen
Eine einzelne HTML-Datei als Datei hinzufügen oder eine vollständige, entpackte Website als Ordner auswählen. Der Editor bewahrt relative Ordnerstrukturen. Die gewünschte HTML-Startdatei auswählen; bevorzugt index.html. Nach Veröffentlichung ist sie direkt im Browser erreichbar. Anwendungen müssen statisch funktionieren (HTML/CSS/JavaScript), keine serverseitigen Programme oder Zugangsdaten. Root-relative Pfade (`/assets/...`) müssen ggf. angepasst werden, relative Pfade funktionieren bei korrekter Struktur. ZIPs mit Websites vorab entpacken. Die Anwendungen sind öffentlich, keine Schüleranmeldung.

## Lokale Vorschau
`Vorschau/index.html` aus dem separaten Vorschau-ZIP öffnen. Die mitgelieferten zwei Materialprojekte enthalten noch keine Originaldateien. Der Editor arbeitet lokal und sendet nichts zu GitHub. Eine lokale Repository-Vorschau aktualisiert man mit `python scripts/build.py` und öffnet anschließend `_site/index.html`; auf GitHub geschieht der Build automatisch. In der Repository-Datei `admin.html` steht der beim Startpaket erzeugte Katalog zur Verfügung; die öffentliche Seite und `_site/admin.html` zeigen den aktuellen Stand. Bestehende Ordner lassen sich immer direkt importieren.

## Grenzen
Editor: max. 500 MiB je Paket, max. 10.000 Dateien; GitHub: max. 100 MiB je regulärer Datei, Browser-Upload max. 25 MiB. GitHub Pages: veröffentlichte Website max. 1 GB. GitHub Desktop ist für größere Dateien und viele Unterordner sinnvoll. Keine echten Benutzerkonten/Serverdatenbank. Die Verwaltung ist sichtbar, gibt aber niemandem Schreibrechte auf das Repository. Nur Personen mit GitHub-Schreibrechten können veröffentlichen. Keine Tokens erforderlich.
