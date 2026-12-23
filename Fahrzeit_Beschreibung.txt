## Fahrzeit 2.3 for AWTRIX NG

Zeigt auf einen Blick, wie lange du gerade von deinem Start zum Ziel brauchst, inklusive aktueller Verkehrslage. Die Daten kommen direkt von TomTom, ohne Home Assistant und ohne eigenen Server.

### Aufbau der Anzeige

- links: das animierte Icon `auto`
- rechts: die Fahrzeit, z. B. `25min` oder `1:30h`
- bei Verzögerung im Wechsel mit dem Aufschlag, z. B. `+5min`

Die Textfarbe zeigt die Verkehrslage, verglichen mit freier Fahrt:

- Grün: Verzögerung unter 15 %
- Orange: ab 15 %
- Rot: ab 35 %

Beide Schwellen sind einstellbar.

### Funktionen

- Start und Ziel als normale Adressen eingeben
- zwei Zeitfenster (je max. 120 Minuten) mit Abfrage jede Minute
- sonst Abfrage alle 2 Minuten
- aktive Zeit einstellbar, außerhalb wird die App übersprungen

### Voraussetzungen

- Ulanzi TC001 mit AWTRIX NG, WLAN mit Internet
- kostenloser TomTom-Developer-Account (keine Kreditkarte nötig)

### TomTom einrichten

1. Auf [developer.tomtom.com](https://developer.tomtom.com) kostenlos registrieren und anmelden.
2. Unter **Keys** einen neuen Key anlegen („Create key“) und z. B. `Fahrzeit` nennen.
3. Bei den Produkten nur **Routing API** und **Geocoding API** ankreuzen.
4. **Domain whitelisting** ausgeschaltet lassen, sonst werden die Abfragen der Uhr sehr wahrscheinlich abgelehnt.
5. Key speichern und vollständig kopieren.

### Installation

1. Auf dieser Seite „Send to AWTRIX“ wählen (oder die Datei herunterladen und unter „Scripts“ als `Fahrzeit` importieren).
2. Für das Icon die Uhr vorher mit deinem AWTRIX-Hub-Konto verbinden, oder das Icon [auto](https://awtrix.de/icons/auto) mit „Send to AWTRIX“ senden.
3. In der Weboberfläche unter **Apps** beim Zahnrad der App den TomTom-Key, Start und Ziel eintragen und speichern.

Adressen am besten vollständig angeben: Straße, Hausnummer, Ort. Prüfe beim ersten Mal, ob die Fahrzeit plausibel ist.

### Einstellungen

| Einstellung | Standard |
|---|---|
| TomTom API Key | leer |
| Start / Ziel | leer |
| Zeitfenster 1: Start / Dauer | 07:00 / 120 min |
| Zeitfenster 2: Start / Dauer | 16:30 / 120 min |
| Aktiv ab / bis (Stunde) | 6 / 20 |
| Orange ab Verzögerung | 15 % |
| Rot ab Verzögerung | 35 % |

- Zeiten im Format `HH:MM`. Dauer 0 schaltet ein Fenster aus.
- Ein Zeitfenster außerhalb der aktiven Zeit aktiviert die App trotzdem.
- Gleicher Wert bei „Aktiv ab“ und „Aktiv bis“ bedeutet rund um die Uhr.

### Verbrauch

Mit den Standardwerten sind es 540 Abfragen pro Tag, rund um die Uhr 960. Der TomTom-Gratistarif nennt 2.500 pro Tag. Prüfe das Limit für deinen Key im TomTom-Dashboard.

### Bedienung

Außerhalb der Zeitfenster lädt die mittlere Taste sofort neu, frühestens 1 Minute nach der letzten Abfrage.

### Datenschutz und Sicherheit

- Start, Ziel und Key werden an TomTom übertragen.
- Der Key liegt im Klartext auf der Uhr. Richte ein Web-Login ein.
- Die TC001 prüft bei HTTPS das Zertifikat nicht. Nutze die App nur in einem Netz, dem du vertraust.
- Teile nie deinen Key, auch nicht in Screenshots.

### Fehlerbehebung

| Anzeige | Bedeutung und Lösung |
|---|---|
| `...` | Noch keine Daten. Kurz warten, dann WLAN und Log prüfen. |
| `SETUP` | Key, Start oder Ziel fehlt. |
| `START?` / `ZIEL?` | Adresse nicht gefunden. Vollständiger eingeben. |
| `FEHL` | Keine aktuellen Daten. Key, Produkte, Limit und Log prüfen. |
| Roter Punkt | Letzte Abfrage fehlgeschlagen, alter Wert bleibt vorerst stehen. |
| `ERR:` | Skriptfehler. Meldung steht in der Weboberfläche und im Log. |

Bei `HTTP 403` in der Adresssuche zusätzlich die **Search API** für den Key aktivieren.

### Credits

- App: Dmitry Korotkiy, [www.dk-ai.de](https://www.dk-ai.de)
- Verkehrs- und Kartendaten: TomTom
- Icon `auto`: PeerOlli, AWTRIX Hub
- Firmware und Scripting: Blueforcer / AWTRIX NG

Privates Projekt, nicht mit TomTom verbunden. Alle Angaben ohne Gewähr, Nutzung auf eigene Verantwortung.
