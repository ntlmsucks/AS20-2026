#!/bin/bash

CYAN='\033[0;36m'
XX='\033[0m'

echo -e "${CYAN}[+] ===== System information ===== [+]${XX}"
# Från LinPEAS, 1_Operative_system.sh rad 38–39 (länk i README)
cat /proc/version 2>/dev/null || uname -a
if command -v lsb_release >/dev/null 2>&1; then
    lsb_release -a
elif [ -r /etc/os-release ]; then
    grep '^PRETTY_NAME=' /etc/os-release
fi
echo ""

echo -e "${CYAN}[+] ===== Universiell crontab ===== [+]${XX}"
cat /etc/crontab
echo ""

echo -e "${CYAN}[+] ===== Lokal användarens crontab =====[+]${XX}"
crontab -l
echo ""

echo -e "${CYAN}[+] ===== Filer med SUID bit satt =====[+]${XX}"
find / -perm -u=s -type f 2>/dev/null
echo ""

echo -e "${CYAN}[+] ===== Filer med GUID bit satt =====[+]${XX}"
find / -perm -u=g -type f 2>/dev/null | head -n 20
echo "...Det finns antagligen fler GUID filer att undersöka"
echo ""

echo -e "${CYAN}[+] ===== Valfri programvara installerad (/opt) =====[+]${XX}"
ls /opt
echo ""

echo -e "${CYAN}[+] ===== Undersöker sudo behörigheter =====[+]${XX}"
sudo -l
echo ""

echo -e "${CYAN}[+] ===== Användarnamn och grupper ======[+]${XX}"
id
echo ""

echo -e "${CYAN}[+] ===== Lyssnande portar ======[+]${XX}"
netstat -ano | grep LISTEN
echo ""

echo -e "${CYAN}[+] ===== Kollar användarens .ssh katalog[+]${XX}"
ls $HOME/.ssh
echo ""
