#!/bin/python3

import sys
import subprocess

if len(sys.argv) != 3:
    print("usage: ./shadow-crack.py shadowfile.txt wordlist.txt")
    sys.exit(1)

file_path = sys.argv[1]
wordlist = sys.argv[2]

open("hashes.txt", "w").close()

with open(file_path, "r") as file:
    for line in file:
        new_list = line.strip().split(":")
        sanitized = new_list[0] + ":" + new_list[1]
        with open("hashes.txt", "a") as hashes_file:
            hashes_file.write(sanitized+"\n")

subprocess.run([
    "john",
    f"--wordlist={wordlist}",
    "--format=crypt",
    "hashes.txt"
], check=False)
