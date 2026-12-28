# AV/EDR testing

Three small scripts for antivirus testing, Windows Defender logs, and VirusTotal hash lookups. Run the antivirus test in a Windows lab where you expect security alerts.

## Antivirus test

`av-test.py` requires Python 3 on Windows. It writes the standard EICAR antivirus test file as `EICAR.txt`, waits three seconds, then tries to read it back.

```powershell
python av-test.py
```

The file is intended to trigger antivirus detection. A failed read alone does not confirm that antivirus blocked it; check the logs too.

![Antivirus test on Windows](full.png)

![Windows Event Viewer logs](log.png)

## Defender logs

`get-telemtry.ps1` shows the four most recent Windows Defender events with IDs 1116 and 1117. Run it in PowerShell:

```powershell
.\get-telemtry.ps1
```

![Defender event output](powershell_log.png)

## VirusTotal lookup

`hash-checker.py` looks up an existing SHA-256 hash in VirusTotal and prints file details, reputation, and a report link. It requires Python 3, `requests`, and a VirusTotal API key. It does not upload files.

From Bash:

```bash
python3 -m pip install requests
export VT_API_KEY="your-api-key"
python3 hash-checker.py <sha256-hash>
```

Replace `<sha256-hash>` with the hash you want to check. A missing result does not mean the file is safe.

![VirusTotal lookup output](hash-checker-example.jpg)
