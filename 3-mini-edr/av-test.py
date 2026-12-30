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

try:
    with open("EICAR.txt", "xb") as eicar:
        eicar.write(eicar_str.encode("ascii"))
except FileExistsError:
    raise SystemExit("EICAR.txt finns redan. Avbryter för att inte skriva över filen.")
except OSError as error:
    raise SystemExit(f"Kunde inte skapa testfilen: {error}. Kontrollera Defender-loggen.")

print("[+] EICAR.txt skapad i nuvarande mapp")
time.sleep(3)

try:
    with open("EICAR.txt", "rb") as eicar:
        if eicar.read() == eicar_str.encode("ascii"):
            print("Testfilen gick fortfarande att läsa efter 3 sekunder")
        else:
            print("Testfilens innehåll har ändrats")
except FileNotFoundError:
    print("Testfilen är borta. Kontrollera Defender-loggen för att se varför.")
except OSError as error:
    raise SystemExit(f"Kunde inte läsa testfilen: {error}. Kontrollera Defender-loggen.")
