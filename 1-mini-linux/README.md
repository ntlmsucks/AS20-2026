# Linux system information

A Bash script that prints system details, cron jobs, file permissions, installed software in `/opt`, sudo permissions, user groups, listening ports, and the contents of `~/.ssh`.

Run on Linux from this folder:

```bash
bash script.sh
```

Requires standard Linux utilities, including `netstat` (usually provided by `net-tools`). The sudo check may prompt for a password, and filesystem searches can take a while. Results depend on your permissions.

![Example system information output](example.png)
