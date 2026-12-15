#!/bin/python3

import sys
import requests
import os

if len(sys.argv) != 2:
    print("usage: ./hash-checker.py <hash>")
    exit()

sha256hash = sys.argv[1]

url = "https://www.virustotal.com/api/v3/files/"
VTlink = "https://www.virustotal.com/gui/file/"
headers = {
     "accept": "application/json",
     "x-apikey": os.getenv("VT_API_KEY")
     }

response= requests.get(url+sha256hash, headers=headers, timeout= 120)

data = response.json()

attributes = data["data"]["attributes"]

print("Filnamn:", attributes.get("meaningful_name"))
print("SHA256:", attributes.get("sha256"))
print("Fil storlek:", attributes.get("size"), "bytes")
print("Omdöme (högre värde = mer pålitlig):", attributes.get("reputation"))

print(f"[*] Mer info: https://www.virustotal.com/gui/file/{sha256hash}")
