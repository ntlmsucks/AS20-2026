# AV/EDR testing

Three small scripts for antivirus testing, Windows Defender logs, and VirusTotal hash lookups. Run the antivirus test in a Windows lab where you expect security alerts.

## Antivirus test

`av-test.py` requires Python 3 on Windows. It writes the standard EICAR antivirus test file as `EICAR.txt`, waits three seconds, then tries to read it back.

```powershell
python av-test.py
```

The file is intended to trigger antivirus detection. A failed read alone does not confirm that antivirus blocked it; check the logs too.

![Antivirus test on Windows](dump.png)

![Windows Event Viewer logs](log.png)

## Defender logs

`get-telemetry.ps1` shows the four most recent Windows Defender events with IDs 1116 and 1117. Run it in PowerShell:

```powershell
.\get-telemetry.ps1
```

Defender logged `Virus:DOS/EICAR_Test_File` (1116). The action was `Quarantine` (1117) and it completed successfully.

![Defender event output](powershell_log.png)

## VirusTotal lookup

`hash-checker.py` looks up an existing SHA-256 hash in VirusTotal and prints detection counts, file details, reputation, and a report link. It requires Python 3, `requests`, and a VirusTotal API key. It does not upload files.

From Bash:

```bash
python3 -m pip install requests
export VT_API_KEY="your-api-key"
read -r -p "SHA-256: " hash
python3 hash-checker.py "$hash"
```

Set `hash` to a SHA-256 value (64 hex characters) before running the lookup. A missing result does not mean the file is safe.

![VirusTotal lookup output](hash-checker-example.jpg)

## Bonus: GitHub Actions

ClamAV scans pushes and pull requests to `main`. On [PR #2](https://github.com/ntlmsucks/AS20-2026/pull/2) it [flagged EICAR](https://github.com/ntlmsucks/AS20-2026/actions/runs/49751061208) and exited with code 1. The [next run](https://github.com/ntlmsucks/AS20-2026/actions/runs/49751381931) passed after the test file was removed.
