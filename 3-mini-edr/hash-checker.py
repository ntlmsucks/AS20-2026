#!/bin/python3

import sys
import requests
import os

if len(sys.argv) != 2:
    print("usage: ./hash-checker.py <hash>")
    sys.exit(1)

api_key = os.getenv("VT_API_KEY")
if not api_key:
    print("VT_API_KEY måste vara satt som en miljövariabel")
    sys.exit(1)

sha256hash = sys.argv[1]

url = "https://www.virustotal.com/api/v3/files/"
VTlink = "https://www.virustotal.com/gui/file/"
headers = {
     "accept": "application/json",
     "x-apikey": os.getenv("VT_API_KEY")
     }

response = requests.get(url+sha256hash, headers=headers, timeout= 120)

if response.status_code == 200:
    print("[+] Hash hittades av VirusTotal")
elif response.status_code == 404:
    print("[-] Hashen hittades inte av VirusTotal")
    sys.exit(0)
elif response.status_code == 401:
    print("[!] Felaktig API-nyckel")
    sys.exit(1)
elif response.status_code == 429:
    print("[!] Rate-limit nådd")
    sys.exit(1)
else:
    print("[!] HTTP fel:", response.status_code)
    sys.exit(1)

data = response.json()

attributes = data["data"]["attributes"]

print("\nFilnamn:", attributes.get("meaningful_name"))
print("SHA256:", attributes.get("sha256"))
print("Fil storlek:", attributes.get("size"), "bytes")
print("Omdöme (högre värde = mer pålitlig):", attributes.get("reputation"))

print(f"\n[*] Mer info: https://www.virustotal.com/gui/file/{sha256hash}")
