#!/bin/python3

import os
import re
import sys

import requests

if len(sys.argv) != 2:
    print("usage: ./hash-checker.py <hash>")
    sys.exit(1)

sha256hash = sys.argv[1]
if not re.fullmatch(r"[a-fA-F0-9]{64}", sha256hash):
    sys.exit("SHA-256 måste bestå av 64 hexadecimala tecken")

api_key = os.getenv("VT_API_KEY")
if not api_key:
    print("VT_API_KEY måste vara satt som en miljövariabel")
    sys.exit(1)

url = "https://www.virustotal.com/api/v3/files/"
headers = {"accept": "application/json", "x-apikey": api_key}

try:
    response = requests.get(url + sha256hash, headers=headers, timeout=30)
except requests.RequestException:
    sys.exit("Kunde inte nå VirusTotal")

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

try:
    attributes = response.json()["data"]["attributes"]
    stats = attributes.get("last_analysis_stats")
except (ValueError, KeyError, TypeError, AttributeError):
    sys.exit("Ogiltigt svar från VirusTotal")

if isinstance(stats, dict) and stats:
    print("Skadlig:", stats.get("malicious", 0))
    print("Misstänkt:", stats.get("suspicious", 0))
    print("Ofarlig:", stats.get("harmless", 0))
    print("Ingen detektion:", stats.get("undetected", 0))
else:
    print("Detektionsstatistik saknas")

print("\nFilnamn:", attributes.get("meaningful_name"))
print("SHA256:", attributes.get("sha256"))
print("Filstorlek:", attributes.get("size"), "bytes")
print("Omdöme (högre värde = mer pålitlig):", attributes.get("reputation"))

print(f"\n[*] Mer info: https://www.virustotal.com/gui/file/{sha256hash}")
