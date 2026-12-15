### AV/EDR Malware test
Repot innehåller två scripts som kan hjälpa i testning av AV och EDR.

### Bonusövning 1
Scriptet `hash-checker.py` använder sig av VirusTotal API:n för att verifiera en hash mot deras databas för att identifiera kända skadliga program. En miljövariabel måste skapas innan programmet körs genom: `export VT_API_KEY="abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijkl"`. Scriptet måste köras med en sha256 hash som argument:
![hash-checker-example](hash-checker-example.jpg)

##### Körning av `av-test.py` i Windows-miljö
![full](full.png)

##### Event-viewer loggar som visar scriptets aktivitet
![log](log.png)

##### Körning av `get-telemtry.py` i Windows miljö
![powershell_log](powershell_log.png)
