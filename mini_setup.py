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
