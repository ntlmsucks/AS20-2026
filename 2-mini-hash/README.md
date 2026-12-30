# Password hashing exercise

A classroom exercise on password hashing and the limits of weak password policies. The sample policy uses nine digits, each from 0–9.

Run `python3 safe-hash.py` from this folder to print ten random MD5 hashes. Each run gives a new set. The original set for the pair exercise is in `my_passwords.txt`.

![Hash generation example](dump.png)

## Exercise results

@andershaslum reported that all 10 sample passwords were recovered. The takeaway: numeric-only passwords and MD5 are a poor combination for password security.

![Reported results](pwned.png)

## Bonus 1: SSM-PIN2

`pin-cracker.py` is my script for the SSM-PIN2 exercise. The main takeaway was that hashing a short PIN several times doesn't give it more possible values.

## Bonus 2: Linux passwords

I tried two versions for this exercise, `shadow-crack.py` and `unshadow-crack.sh`. The Python version handles the file format itself. The shell version uses `unshadow` for that part. The sample file `yescrypt_examples.hash` has three entries.

![Bonus exercise output](shadow-crack-example.jpg)
