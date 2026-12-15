### Ganska osäker hash generator

Password policy: 9 siffror från 0-9

![dump](dump.png)

### Bonusövning 2
Jag skapade två script för den bonusövningen `shadow-crack.py` och `unshadow-crack.sh`. 

`shadow-crack.py` tar en fil i shadow format och outputtar en fil i formatet `användarnamn:hash` (som exempelfilen yescrypt\_examples.hash), och sen knäcker den med john. `unshadow-crack.sh` använder `unshadow` vilket kräver root behörigheter men simplifierar hela processen en hel del. Jag skapade `shadow-crack.py` först innan jag märkte att man skulle anända `unshadow` så jag slängde in båda scripten i repon.

![shadow-crack-example](shadow-crack-example.jpg)

## 🔓 Säkerhetsuppdatering från @andershaslum
10 av 10 lösenord knäckta! Enbart siffror i MD5 var ungefär lika säkert som att gömma extranyckeln under dörrmattan. Jättekul uppgift!

![Pwned](pwned.png)
