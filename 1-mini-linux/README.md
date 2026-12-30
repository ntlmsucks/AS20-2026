# Linux system information

A Bash script that prints system details, cron jobs, file permissions, installed software in `/opt`, sudo permissions, user groups, listening ports, and the contents of `~/.ssh`.

Run on Linux from this folder:

```bash
bash script.sh
```

Requires standard Linux utilities, including `netstat` (usually provided by `net-tools`). The sudo check may prompt for a password, and filesystem searches can take a while. Results depend on your permissions.

![Example system information output](dump.png)

## LinPEAS

I used two commands from [LinPEAS](https://github.com/peass-ng/PEASS-ng/blob/c547257dfd8e6fa246b2fcc3b0c5cb7b7ecd2b92/linPEAS/builder/linpeas_parts/1_system_information/1_Operative_system.sh#L38-L39). `cat /proc/version` shows the kernel build and `lsb_release -a` shows the Linux distribution and version.

## SSH signing

I use an Ed25519 key to sign commits. The `-t ed25519` flag in `ssh-keygen` picks the key type. Git signs each commit locally and GitHub uses the public key to verify it.
