#!/bin/bash

if [ "$EUID" -ne 0 ]; then
    echo "this script needs to be run as root"
    exit 1
fi

if [ $# -ne 1 ]; then
    echo "usage: sudo $0 <wordlist>"
    exit 1
fi

unshadow /etc/passwd /etc/shadow > hashes.txt
john --wordlist=$1 --format=crypt hashes.txt
