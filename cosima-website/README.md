# Website Cosima Tennis Club e.V.

Statische Website ohne Cookies, ohne Tracking und ohne fremde Schriften. Läuft auf GitHub Pages.

## Seiten

| Datei | Inhalt |
|---|---|
| `index.html` | Startseite: Einstieg, Direkt zu (Platz buchen, Tennisschule, Ela Mama, Mitglied werden), Schwarzes Brett, der Club, Überblick |
| `anlage.html` | Plätze, Terrasse, Fakten, Fotogalerie |
| `mitgliedschaft.html` | Drei Schritte (zuerst Kontakt zum Vorstand), Jahresbeiträge |
| `training.html` | Tennisschule Mazany, Anmeldung über Sportision |
| `vereinsleben.html` | Feste, Camps, Termine |
| `partner.html` | Partner und „Partner werden“ |
| `kontakt.html` | Adresse, Anfahrt, Online-Links, Karte (lädt erst nach Klick) |
| `impressum.html`, `datenschutz.html` | Rechtstexte, gelb markierte Stellen vor dem Livegang ausfüllen |
| `brett-bearbeiten.html` | Bearbeitungsseite für das Schwarze Brett (nur für den Vorstand) |

Gemeinsam genutzt: `css/cosima.css`, `js/cosima.js`, `fonts/archivo.woff2` (Archivo, SIL Open Font License).

## Ändern

Die Seiten werden aus `../werkzeug/vorlage.html` erzeugt. Kopfzeile, Menü und Fußzeile stehen
dort nur einmal. Nach einer Änderung im Hauptordner des Repositorys ausführen:

    python3 werkzeug/bauen.py

Kleine Textkorrekturen gehen auch direkt in der jeweiligen HTML-Datei; sie werden beim nächsten
Bauen aber von der Vorlage überschrieben. Also lieber in der Vorlage ändern.

- **Termine:** in der Vorlage (und damit in `js/cosima.js`) die Liste `TERMINE` am Anfang des Skripts.
  Nur kommende Termine eintragen, vergangene blendet die Seite selbst aus.
- **Fotos:** siehe `img/fotos/LIESMICH.txt`.
- **Partner:** in der Vorlage im Abschnitt `id="partner"` pro Partner ein `<li>`.

## Schwarzes Brett

Die Aushänge auf der Startseite stehen in `daten/brett.json`. Der Vorstand pflegt sie über
`brett-bearbeiten.html` (z. B. https://thyssenvekst.github.io/cosima/cosima-website/brett-bearbeiten.html):

1. Einmalig auf github.com einen *Fine-grained Personal Access Token* anlegen: nur dieses
   Repository, Berechtigung „Contents: Read and write“, sonst nichts.
2. Auf der Bearbeitungsseite mit diesem Schlüssel anmelden, Aushang schreiben, „Veröffentlichen“.
3. Die Seite speichert dabei `daten/brett.json` im Branch `main`; GitHub Pages zeigt den neuen
   Stand nach etwa einer Minute.

Felder je Aushang: `datum`, `titel`, `text`, `bis` (optional, danach ausgeblendet), `wichtig` (steht oben).
Die Datei lässt sich auch direkt auf github.com bearbeiten.
