# MiniAkku: Ladestand deines MINI auf der Ulanzi TC001

Zeigt Daten deines elektrifizierten MINI direkt aus BMW CarData, ohne Home Assistant und ohne eigenen Server.

**Autor:** Dmitry Korotkiy · https://www.dk-ai.de

## Funktionen
- Akkustand, Restreichweite, Ladestatus und prognostizierte Reichweite beim Laden
- Jeder der vier Werte ist in den App-Einstellungen ein- und ausschaltbar
- Werte wechseln alle 3 Sekunden, die mittlere Taste schaltet weiter
- Farben: grün über 50 %, orange von 20 bis 50 %, rot unter 20 %
- Benachrichtigung mit Ton bei niedrigem Akku (Schwelle einstellbar)
- Roter Punkt oben rechts, wenn eine Abfrage fehlschlägt

## Voraussetzungen
- Ulanzi TC001 mit AWTRIX NG
- Elektro- oder Plug-in-Hybrid-MINI mit aktivem ConnectedDrive-Vertrag, du bist Hauptnutzer
- **Im Auto aktiviert:** Datenschutz → MINI Berechtigungen → „MINI App und Portal“ (benötigt die Berechtigung „Standort“). Nur dann schickt das Auto die Daten an das MINI-Portal.
- Computer mit Python 3 (nur für die Einrichtung)

## Installation
Prüfe zuerst im Auto, ob unter Datenschutz „MINI App und Portal“ eingeschaltet ist (siehe Voraussetzungen).

1. **Client ID anlegen:** Im MINI-Portal unter „MINI CarData“ eine Client ID erzeugen und dafür die **CarData API** abonnieren.
2. **Anmelden:** Den Code unten als `mini_setup.py` speichern und im Terminal `python3 mini_setup.py` starten. Client ID eingeben, den angezeigten Link öffnen, mit der MINI ID bestätigen, dann Enter drücken.
3. **CarData Streaming einrichten:** Im MINI-Portal unter „MINI CarData“ bei CarData Streaming die Datenauswahl öffnen und diese 4 Attribute aktivieren:
   - `vehicle.drivetrain.batteryManagement.header` (Akkustand in %)
   - `vehicle.drivetrain.electricEngine.kombiRemainingElectricRange` (Restreichweite in km)
   - `vehicle.drivetrain.electricEngine.charging.status` (Ladestatus)
   - `vehicle.drivetrain.electricEngine.remainingElectricRange` (prognostizierte Reichweite beim Laden)
4. **App installieren:** Auf dieser Seite „Send to AWTRIX“ wählen (oder die Datei herunterladen und unter „Scripts“ importieren). Für das Icon `mini` muss die Uhr mit deinem AWTRIX-Hub-Konto verbunden sein.
5. **Einstellungen:** Beim Zahnrad der App Client ID, Refresh Token, VIN und Container ID aus dem Setup eintragen und speichern.

Nach dem Start kann es einen Moment dauern, bis die ersten Werte erscheinen.

## Gut zu wissen
- BMW erlaubt höchstens 50 Abfragen pro Tag. Die App fragt frühestens alle 30 Minuten ab, die Werte sind also nicht live.
- Der Refresh Token gilt zwei Wochen und wird bei jeder Abfrage erneuert. War die Uhr länger aus, das Setup erneut ausführen. Ist das Container-Limit erreicht, alte Container löschen.
- Bei `ERR:` oder rotem Punkt ins Log schauen.

## Sicherheit
Der Token liegt im Klartext auf der Uhr. Richte ein Web-Login ein. Die TC001 prüft bei HTTPS das Zertifikat nicht, nutze die App daher nur in einem Netz, dem du vertraust. Teile nie deine Tokens oder deine VIN.

## Hinweis
Privates Projekt, nicht mit BMW oder MINI verbunden und nicht von ihnen unterstützt. Nutzung auf eigene Verantwortung.

## mini_setup.py
```python
#!/usr/bin/env python3
"""Einmalige Anmeldung bei BMW CarData. Aufruf: python3 mini_setup.py"""
import base64, hashlib, json, secrets, urllib.error, urllib.parse, urllib.request

AUTH = "https://customer.bmwgroup.com/gcdm/oauth"
API = "https://api-cardata.bmwgroup.com/customers"
KEYS = ["vehicle.drivetrain.batteryManagement.header",
        "vehicle.drivetrain.electricEngine.charging.level",
        "vehicle.drivetrain.electricEngine.charging.status",
        "vehicle.drivetrain.electricEngine.kombiRemainingElectricRange",
        "vehicle.drivetrain.electricEngine.remainingElectricRange"]

def call(url, data=None, headers={}):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, headers)) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Fehler {e.code}: {e.read().decode()}")

def form(path, **f):
    return call(AUTH + path, urllib.parse.urlencode(f).encode(),
                {"Content-Type": "application/x-www-form-urlencoded"})

cid = input("Client ID: ").strip()
verifier = secrets.token_urlsafe(48)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
dc = form("/device/code", client_id=cid, response_type="device_code",
          scope="authenticate_user openid cardata:api:read",
          code_challenge=challenge, code_challenge_method="S256")
print("\nIm Browser öffnen:", dc.get("verification_uri_complete") or dc["verification_uri"])
print("Code:", dc["user_code"])
input("Mit MINI ID anmelden, bestätigen, dann Enter drücken ...")
tok = form("/token", client_id=cid, device_code=dc["device_code"], code_verifier=verifier,
           grant_type="urn:ietf:params:oauth:grant-type:device_code")

head = {"Authorization": "Bearer " + tok["access_token"], "x-version": "v1",
        "Content-Type": "application/json", "Accept": "application/json"}
cont = call(API + "/containers", json.dumps(
    {"name": "awtrix", "purpose": "awtrix", "technicalDescriptors": KEYS}).encode(), head)
cars = call(API + "/vehicles/mappings", headers=head)

print("\n--- In die App-Einstellungen der Uhr eintragen ---")
print("Client ID:    ", cid)
print("Refresh Token:", tok["refresh_token"])
print("Container ID: ", cont["containerId"])
print("VIN / Fahrzeuge:", json.dumps(cars))
```
