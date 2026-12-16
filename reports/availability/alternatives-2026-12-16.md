# Works-everywhere alternatives: proof report, 2026-12-16

Each alternative in `availability_alt.tsv` (values substituted) ran in each system's cloud image, booted offline in a throwaway VM, as a user without sudo or doas rights (its login shell and PATH, from its home, stdin /dev/null, at most 10 s). `ok`: exit 0 and output on stdout. The site shows an alternative only when it is `ok` on every system.

| System | Image sha256 | Proven on |
| --- | --- | --- |
| ubuntu-24.04 | 04e8f2461a16a44e78a370284471f29616cdd9baf1893df25807b71f985b6c94 | 2026-12-16 |
| debian-12 | b94ebc662796cbd4fd1f5053ce63b59ebc56e034f8f550689713c0cae493310e | 2026-12-16 |
| rocky-9 | 4f88f4209de50813d8054ab97309e7169a580206a0c4ea04f375d36c4846d50e | 2026-12-16 |
| fedora | 50bdc5e70f6a24f540932d15411c1c6ae9fcfa40fb990d876d83c5cc823b2ad0 | 2026-12-16 |
| alpine | 511499c4f3336028563ef0b8477a663df839674e90e7c10987314488026095ac | 2026-12-16 |

## Totals

| System | ok | fail | ? |
| --- | ---: | ---: | ---: |
| ubuntu-24.04 | 14 | 0 | 0 |
| debian-12 | 14 | 0 | 0 |
| rocky-9 | 14 | 0 | 0 |
| fedora | 14 | 0 | 0 |
| alpine | 14 | 0 | 0 |

## Per-system commands

Each tip of `availability_tips.tsv` (its check, values substituted) ran the same way, only on the systems it lists (`?` on the others, not counted here). The site shows a tip only when it is `ok` on every system it lists.

| System | ok | fail |
| --- | ---: | ---: |
| ubuntu-24.04 | 2 | 0 |
| debian-12 | 8 | 0 |
| rocky-9 | 7 | 0 |
| fedora | 10 | 0 |
| alpine | 18 | 0 |

## Failures

None.

## Proven on every system

- `bash`: `sh -n /etc/profile && echo syntax ok`
- `dig`: `getent hosts localhost`
- `ethtool`: `grep . /sys/class/net/lo/operstate /sys/class/net/lo/statistics/*_errors`
- `findmnt`: `cat /proc/mounts`
- `hostnamectl`: `uname -nrm; grep PRETTY_NAME /etc/os-release`
- `iostat`: `cat /proc/diskstats`
- `lsb_release`: `cat /etc/os-release`
- `lsblk`: `cat /proc/partitions`
- `lsof`: `ls -l /proc/self/fd`
- `namei`: `ls -ld / /etc /etc/passwd`
- `networkctl`: `ip addr`
- `pidstat`: `top -bn1 | head -n 15`
- `resolvectl`: `getent hosts localhost`
- `vmstat`: `top -bn1 | head -n 5`

## The unprivileged user

| System | User | Groups | Login shell | Login PATH | Timeout |
| --- | --- | --- | --- | --- | --- |
| alpine | probealt | probealt | /bin/sh | /usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin | timeout |
| debian-12 | probealt | probealt | /bin/bash | /usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games | timeout |
| fedora | probealt | probealt | /bin/bash | /home/probealt/.local/bin:/home/probealt/bin:/usr/local/bin:/usr/bin | timeout |
| rocky-9 | probealt | probealt | /bin/bash | /home/probealt/.local/bin:/home/probealt/bin:/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin | timeout |
| ubuntu-24.04 | probealt | probealt | /bin/bash | /usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin | timeout |

Kept from an earlier run: none.

## This run

- Proven: `ubuntu-24.04`, `debian-12`, `rocky-9`, `fedora`, `alpine`
- Could not be proven: none
- Run time: 1 min 12 s
