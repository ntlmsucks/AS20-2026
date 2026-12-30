# MD5 exercise

For this exercise I used ten random passwords, each nine digits long (0–9). I shared the MD5 hashes with my partner in `my_passwords.txt`.

## Generate a sample

From this folder, run:

```bash
python3 safe-hash.py
```

The script prints one MD5 hash per line. Each run generates new passwords and leaves `my_passwords.txt` unchanged.

![Hash generation example](dump.png)

## Exercise results

@andershaslum reported that all 10 sample passwords were recovered. The takeaway: numeric-only passwords and MD5 are a poor combination for password security.

![Reported results](pwned.png)

## Bonus 1: SSM-PIN2

`pin-cracker.py` is my script for the SSM-PIN2 exercise. The main takeaway was that hashing a short PIN several times doesn't give it more possible values.

## Bonus 2: Linux passwords

I tried two versions for this exercise, `shadow-crack.py` and `unshadow-crack.sh`. The Python version handles the file format itself. The shell version uses `unshadow` for that part. The sample file `yescrypt_examples.hash` has three entries.

![Bonus exercise output](shadow-crack-example.jpg)
