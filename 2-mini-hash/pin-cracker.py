#!/bin/python3

import hashlib

correct_hash = "724fbb027396e86ab68c116ad40fb9b6ebba09fb"

for i in range(1_000_000):
    num = f"{i:06d}"

    md5 = hashlib.md5(num.encode()).digest()
    sha1 = hashlib.sha1(md5).hexdigest()

    if sha1 == correct_hash:
        print(num)
        break
