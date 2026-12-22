# Sources for the audit of chapters 27 to 57

"VM" is a run on 22 December 2026 in throwaway VMs of the five systems (Ubuntu 24.04.5, Debian 12, Rocky 9.9, Fedora 45,
Alpine 3.24.4), booted offline (QEMU `restrict=on`). Packages a fresh image does not have were installed in a first,
separate boot. The commands ran as `reader`, a user with `sudo` (Alpine: `doas`) rights and in no other group. Raw output:
`labs/vm/runs/task0*-20261222-*` (git-ignored). Pages were read on 22 December 2026.

## Task 0, part A: the firewall rollback

| Fact | Proof |
|---|---|
| `at` is on none of the five fresh systems | `availability.tsv`, row `at`; VM: `at: command not found`, exit 127, on all five |
| `sudo systemd-run --on-active=5min --unit=undo-fw /usr/sbin/ufw --force disable` turns the firewall off and gives SSH back | VM, Ubuntu: armed at 11:14:26 and listed by `systemctl list-timers undo-fw.timer`; `ufw --force enable` without an SSH rule; a new SSH connection timed out; the service ran at 11:19:27 ("Firewall stopped and disabled on system startup"); a new SSH connection worked |
| the same command with `--on-active=20s` | VM, Debian, Rocky (ufw from EPEL) and Fedora: the timer fired, `ufw` said "Firewall stopped and disabled" |
| `sudo systemctl stop undo-fw.timer` cancels it | VM, all four systemd systems: "0 timers listed", and the firewall still active 90 to 100 s later (the timer was set to 20 s) |
| a second timer with the same name is refused while the first one waits; after it fired or was stopped, the name is free again | VM, Ubuntu: "Unit undo-fw.timer was already loaded or has a fragment file"; later runs with the same name worked |
| plain `ufw disable` does not wait for an answer when a timer runs it | VM, Ubuntu: "Firewall stopped and disabled on system startup". The chapters use `--force` anyway, so one form is taught |
| the timer may run up to a minute late | https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html : `AccuracySec=` "Defaults to 1min" (VM: 1 s late) |
| the netplan rollback of 42 | VM, Ubuntu: `sudo cp -a /etc/netplan /root/netplan-backup`, a changed file, the timer (2 s instead of 10 min): the file was back, `netplan apply` ended without an error |
| the DOCKER-USER rollback of 37, and its sample output | VM, Ubuntu with docker.io: timer listed (sample copied from this run), rule inserted; with a 2 s timer the chain was empty again |
| the quarantine rollback of 37 | VM, Ubuntu: `/usr/sbin/nft delete table inet quarantine` from a 2 s timer removed the table |
| Alpine has no systemd | `availability.tsv`, row `systemd-run` |
| the Alpine line of 42 and of the ufw card | VM, Alpine with the package ufw: armed in one login session and logged out; the job was still in the process list; `ufw --force enable` without an SSH rule; a new SSH connection timed out; 300 s after arming the firewall was off and a new SSH connection worked. The cancel line ended the job, and the firewall was still active 40 s later (that job was set to 30 s) |
