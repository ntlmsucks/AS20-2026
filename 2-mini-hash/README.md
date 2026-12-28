# Password hashing exercise

A classroom exercise on password hashing and the limits of weak password policies. The sample policy uses nine digits, each from 0–9.

The folder includes Python and shell scripts, sample hash files, and screenshots from the exercise. These are course materials, not a password-storage implementation for real applications.

![Hash generation example](dump.png)

## Exercise results

The bonus exercise covered Linux password-file formats.

![Bonus exercise output](shadow-crack-example.jpg)

@andershaslum reported that all 10 sample passwords were recovered. The takeaway: numeric-only passwords and MD5 are a poor combination for password security.

![Reported results](pwned.png)
