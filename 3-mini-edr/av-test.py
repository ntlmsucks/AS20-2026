import platform
import hashlib
import time

if platform.system() == "Windows":
    print("Windows upptäckt, programmet fortsätter")
else:
    print(f"{platform.system()} upptäckt, scriptet är avsett för Windows")
    exit()

# Använd raw string (r"...") så att \P bevaras exakt byte för byte
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Beräkna SHA-256 IOC och skriv ut en klickbar länk till VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

with open ("EICAR.txt", "w") as eicar:
    eicar.write("X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*")
    eicar.close()
    print("[+] EICAR.txt skapad i nuvarande mapp\n")

time.sleep(3)

try:
    with open("EICAR.txt", "r") as eicar:
        fil_inehåll = eicar.read()
        if fil_inehåll == eicar_str:
            print("[!!!] Filen kunde läsas, AV agerade långsamt eller inte alls")
except:
    print("[OK] EICAR.txt kunde inte läsas, ditt AV hanterade den")
