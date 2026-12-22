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
| the DOCKER-USER rollback of 37, and the timer lines of its sample (the rule table below them is older: this run prints protocol `6`, the sample shows `tcp`) | VM, Ubuntu with docker.io: timer listed (timer lines copied from this run), rule inserted; with a 2 s timer the chain was empty again |
| the quarantine rollback of 37 | VM, Ubuntu: `/usr/sbin/nft delete table inet quarantine` from a 2 s timer removed the table |
| Alpine has no systemd | `availability.tsv`, row `systemd-run` |
| the Alpine line of 42 and of the ufw card | VM, Alpine with the package ufw: armed in one login session and logged out; the job was still in the process list; `ufw --force enable` without an SSH rule; a new SSH connection timed out; 300 s after arming the firewall was off and a new SSH connection worked. The cancel line ended the job, and the firewall was still active 40 s later (that job was set to 30 s) |

### After the review: one paste must never leave the reader without a rollback

| Fact | Proof |
|---|---|
| the old block of 42 pasted whole enabled the firewall and cancelled the timer before any login | VM, Ubuntu, through a terminal (bracketed paste, `y` typed): firewall active, "0 timers listed" |
| in a terminal without bracketed paste the first `sudo` line swallows the rest of the paste, so no timer is armed and `list-timers` prints nothing | VM, Ubuntu, Debian, Rocky, Fedora. On Alpine (`doas`, ash) all pasted lines ran. This is why arming and enabling are two blocks and the reader must see the timer |
| the new blocks of 42 | VM, Ubuntu, Debian, Rocky, Fedora: each pasted block (bracketed paste) ran to its end, `systemctl list-timers` showed the timer, `ufw enable` waited for the typed `y`, a new login worked, the timer was still waiting until the cancel block |
| blocks 1 and 2 of 37, step 1, pasted from a network the SSH rule does not allow | VM, Ubuntu: a new login timed out; the timer turned ufw off after 5 minutes; a new login worked |
| while a timer waits, its name is taken; after `systemctl stop` it can be armed again | VM, Ubuntu: the second `systemd-run` said "already loaded", `list-timers` still showed the old time (4min 28s); stop, arm again: 4min 59s |
| a rollback that fails keeps its name until `reset-failed` | VM, Ubuntu: the delay was already removed when the timer fired; the next arming said "Unit undo-tc.service was already loaded", `systemctl stop undo-tc.timer` said "not loaded", and only after `reset-failed` arming worked |
| the netplan rollback puts the whole folder back | VM, Ubuntu, with an old `/root/netplan-backup` in place (40 s instead of 10 min): an added file with a wrong address and a changed file cut the connection (a new login timed out); after the timer the folder was the same as before, the added file was gone, and a new login worked |
| the quarantine blocks of 37, and the four lines of its sample | VM, Ubuntu (40 s instead of 5 min): a new login timed out, the timer removed the table, a new login worked |
| the traffic-shaping rollback of 24 and 32 | VM, Ubuntu: timer listed, `tc qdisc add ... netem delay 40ms`, and after the timer the delay was gone |
| `ufw allow 22/tcp` works on all five; on Rocky and Fedora it prints "ERROR: problem running" (exit 1) before the first enable, yet the rule is saved | VM, all five: `ufw show added` lists `ufw allow 22/tcp`; after `ufw enable` the rule is active and a new login works |
| Alpine: the file keeps only the last number | VM, Alpine: armed twice, `ps` shows two jobs; the cancel line ends the newer one, `doas kill NUMBER` the older one |
| a normal user sees nothing with `journalctl -u undo-fw` | VM, Ubuntu: a hint and "No entries"; with `sudo` the three lines of the rollback |
| `nc -w 3` on a dropped port | VM: Ubuntu and Debian "timed out: Operation now in progress"; Fedora "failed: Connection timed out"; Rocky "Ncat: TIMEOUT."; Alpine "Operation timed out" |

Runs that failed or were odd:

- The first Alpine run (`task0-*`) shows no waiting job after the logout, and the firewall stayed on. The arming command had printed nothing and
  its errors were not saved, so this looks like a fault of the test script. The next run (`task0b-*`), typed into a terminal, worked.
- The certbot script (part C) stopped with `KeyError: 'server'` after certbot's own code had made the three folders; only their modes were used.
- In 35 only `echo dump | gzip | sudo tee ...` ran, not the `docker compose` lines before it.
- `vmctl`'s prepared Ubuntu image was missing, so the Ubuntu runs use the plain cloud image.
- `task0r-*`: the first tc and netplan runs had an empty interface name (fault of the test script). They were repeated in a later run; one start in between stopped at once
  with a NameError of the test script.
  The empty name still showed two things: a failed rollback keeps its name, and the netplan rollback also repairs a file with broken YAML.
- The first try of the new blocks on Debian and Rocky hung: `systemctl list-timers` opened its pager in a test terminal of size zero.
  With a normal size (30 lines, 120 columns) the pager closes by itself and the blocks ran to the end.

## Task 0, part B: forms that mislead or fail

| Fact | Proof |
|---|---|
| `dnf history` without a subcommand fails on Fedora; `dnf history list` works on Rocky and Fedora | VM: Fedora `Missing command.`, exit 2; Rocky lists. Also https://dnf5.readthedocs.io/en/latest/changes_from_dnf4.7.html |
| `dnf history undo last` and `dnf history info 1` are accepted by both | VM, Rocky and Fedora (`--assumeno`): both print the transaction |
| `iostat -xy` leaves out the since-boot report and still prints the number of reports asked for | VM, all five (Alpine with the package sysstat; its own BusyBox `iostat` was not tested): `-xy 5 2` prints 2, `-xy 2 1` prints 1, `-xym 1 3` prints 3. https://man7.org/linux/man-pages/man1/iostat.1.html (`-y`: "Omit first report with statistics since system boot") |
| `nc -z` without `-w` hangs on a port that drops packets | VM, Ubuntu: 2 min 15 s without, 3 s with `-w 3` (Fedora: 2 min 13 s and 3 s) |
| `nc -zv -w 3` is accepted on all five; a closed port prints nothing on Alpine and exits 1 | VM, all five |
| Helm 4 renames `--atomic` to `--rollback-on-failure`; `--atomic` stays as a deprecated name | https://raw.githubusercontent.com/helm/helm/main/pkg/cmd/upgrade.go (`MarkDeprecated("atomic", "use --rollback-on-failure instead")`) |
| 57: a normal user gets no system messages from `journalctl`, no process names from `ss -ltnp`, "no hostkeys available" from `sshd -t` and "Permission denied" from `visudo -c`; with `sudo` all four work | VM, Ubuntu |
| `sops -e` and `sops -d` need no change: both are still global flags and are not marked deprecated | https://raw.githubusercontent.com/getsops/sops/main/cmd/sops/main.go (flags "decrypt, d" and "encrypt, e", lines 1732 and 1736); https://github.com/getsops/sops/releases/tag/v3.9.0 (adds the `encrypt` and `decrypt` subcommands; deprecates only `--background`) |

### `nc` with a time limit in chapters 01 to 26 and the cards

| Fact | Proof |
|---|---|
| `nc -zv -w 3` on an open, a closed and a dropped port; `nc -zvu -w 3` is accepted | VM, all five; the timeout line of 02 is Ubuntu's; Fedora 45 says "failed: Connection timed out" |
| a port range (`8000-8010`) works with the `nc` of Ubuntu, Debian and Fedora; with `-w 3` one dropped port in the range cost 3 s | VM. Rocky's ncat says "Invalid port number", Alpine's BusyBox nc "bad port" |
| on macOS the limit for connecting is `-G 3`; `-w` there is for an idle connection | https://raw.githubusercontent.com/apple-oss-distributions/netcat/main/nc.1 ("-G conntimeout: TCP connection timeout in seconds") and netcat.c (sets `TCP_CONNECTIONTIMEOUT`). Read 22 December 2026, not run on a Mac |
| `nc host 9000` in 02 stays without `-w`: the option also ends an idle connection | https://man.openbsd.org/nc.1 ("Connections which cannot be established or are idle timeout after timeout seconds"), read 22 December 2026 |

## Task 0, part C: `*` and `>` in folders only root may read

The user's own shell expands `*` and opens `>` before `sudo` starts. Every changed line was run in its old and its new form
as `reader` in the Ubuntu VM, with made-up files in the real folders; the old form failed or found nothing, the new form
worked. Exceptions: `multitail` and `kubectl` are not installed there, `docker logs` had no container and `ens3` does not
exist, so for those lines only the folder or the `>` was proven; the Kubernetes folders were made by hand with the modes below.
So were the two renewal files.

| Folder | Mode | Proof |
|---|---|---|
| `/var/log/apache2` | 750 root:adm (Alpine 2750 root:wheel) | VM, Ubuntu, Debian, Alpine |
| `/var/log/httpd` | 700 root:root | VM, Rocky, Fedora |
| `/var/log/nginx` | 755 on Ubuntu, Debian and Alpine; 711 on Rocky and Fedora | VM, all five |
| `/var/lib/docker`, `/var/lib/docker/containers` | 710 root:root | VM, Ubuntu, Debian, Fedora |
| `/root` | 700 (Rocky, Fedora 550) | VM, all five |
| `/home/USER` | 750 on Ubuntu, 700 on Rocky and Fedora, 755 on Debian and Alpine | VM, all five |
| `/etc/letsencrypt/renewal`, `live`, `archive` | 700 when certbot creates them | VM, Ubuntu: certbot 2.9.0's own `new_lineage` code made them 700; the same code today: https://raw.githubusercontent.com/certbot/certbot/main/certbot/src/certbot/_internal/storage.py (`filesystem.makedirs(i, 0o700)`) |
| `/var/log/pods` | 750 | https://raw.githubusercontent.com/kubernetes/kubernetes/master/pkg/kubelet/kubelet.go (`MkdirAll(kl.getPodLogsDir(), 0750)`; the same in v1.30.0) |
| `/etc/kubernetes/manifests` | 700 when kubeadm creates it; the kubelet package may have created it before with its own mode | https://raw.githubusercontent.com/kubernetes/kubernetes/master/cmd/kubeadm/app/util/staticpod/utils.go (`MkdirAll(manifestDir, 0700)`); https://raw.githubusercontent.com/kubernetes/release/master/cmd/krel/templates/latest/kubelet/kubelet.spec |
| `/etc/wazuh-indexer/certs` | 500, set by the command itself | VM, Ubuntu |
| the secrets folder of 49 | 750 for user 65534, set two lines above | VM, Ubuntu |

Not changed, because everyone may read the folder: `/etc/apache2`, `/etc/netplan`, `/etc/cron*`, `/etc/php`, `/var/log`,
`/var/backups` (VM, or the packages' defaults); `/etc/dokploy`
(755: https://dokploy.com/install.sh, and `mkdirSync` without a mode in
https://raw.githubusercontent.com/Dokploy/dokploy/canary/packages/server/src/setup/config-paths.ts).

## Task L: lock-out faults

VM runs on 22 December 2026, offline, on the same five systems plus an Ubuntu 24.04 image with MariaDB; the
commands ran as `reader` and as each system's own login. Raw output: `labs/vm/runs/lockout-20261222-*` and
`lockout2-20261222-*` (git-ignored). The blocks were read out of the chapters as written; only the 5-minute
delay was shortened to 20 to 40 s.

| Fact | Proof |
|---|---|
| SSH profile names of ufw: `OpenSSH` (Ubuntu), `SSH` (Rocky, Fedora, Alpine), both (Debian); both open 22/tcp | VM, `ufw app list` and `/etc/ufw/applications.d/` on all five |
| `sudo systemd-run --on-active=5min --unit=undo-fw ...` prints `Running timer as unit: undo-fw.timer` and `Will run service as unit: undo-fw.service` | VM, Ubuntu |
| a second arm with the same name: `Unit undo-sshd.timer was already loaded or has a fragment file`; after a failed run the message names the `.service`, `stop NAME.timer` answers `not loaded`, and `reset-failed NAME` frees the name | VM, Ubuntu (undo-sshd, undo-docker-user), Rocky |
| cancelling twice: the second `systemctl stop` answers `Unit undo-fw.timer not loaded.` | VM, Ubuntu |
| `ufw delete 1` asks `Proceed with operation (y|n)?` (`y` deletes; with no input it prints `Aborted`); delete by rule (`delete allow from ... proto tcp`, `delete allow OpenSSH`, `delete deny out 443/tcp`, `delete allow 22/tcp`) asks nothing and removes the v6 twin too | VM, Ubuntu |
| the 53 rollback `/usr/sbin/ufw allow 22/tcp`: deleting the only SSH rule cut a new login; the timer added the rule back and a new login worked | VM, Ubuntu |
| AllowGroups drop-in of 37 without the reader's own login in the group: new login refused (`Permission denied (publickey)`); the undo-sshd timer removed the drop-in and a new login worked; the `systemctl reload ssh || systemctl reload sshd` form works on Rocky (first half fails, second reloads) | VM, Ubuntu and Rocky |
| the 37 steps as written, with your own login added to `sshusers`: `getent group sshusers` lists it, the drop-in applies (`allowgroups sshusers`, `permitrootlogin no`), a new login works, the timer is cancelled and the drop-in stays | VM, Ubuntu (OpenSSH 9.6p1) and Rocky (OpenSSH 9.9p1) |
| `sed 's/^AllowUsers .*/& root@192.0.2.10/'` keeps the names; the old `AllowUsers ops root@...` form refused the reader's login; the undo-sshd copy-back timer restored the file (`diff` identical) and the login | VM, Ubuntu and Rocky |
| `sudo visudo -cf ~/deploy.sudoers` prints `/home/reader/deploy.sudoers: parsed OK`; a broken file: `syntax error`, exit 1, and `sudo` keeps working; `install -m 440 -o root -g root` gives `-r--r----- root root` | VM, Ubuntu |
| `usermod -L -e 1 -s /usr/sbin/nologin` stops a key login; `usermod -U -e '' -s /bin/bash` warns about a passwordless account, exits 0, and key logins work again | VM, Ubuntu; https://man7.org/linux/man-pages/man8/usermod.8.html ("if you wish to lock the account (not only access with a password), you should also set the EXPIRE_DATE to 1") |
| a certificate login is logged as `Accepted publickey ... ED25519-CERT ... ID alice (serial 0) CA ED25519 ...` | VM, Ubuntu, `journalctl -u ssh` |
| `$SSH_CLIENT` holds `CLIENT_IP CLIENT_PORT SERVER_PORT` in an SSH session | VM, Ubuntu (`10.0.2.2 40550 22`) |
| the DOCKER-USER timers of 37 and 44 delete only their own rule: a rule added before stays, the 44 RETURN rules stay; a `-D` with no matching rule fails (`Bad rule`) and leaves the unit failed | VM, Ubuntu, Docker 29.1.3; `ip6tables -S DOCKER-USER` exists too |
| the Portainer backup line (`alpine tar czf ... -C /v .`) writes a readable archive of the volume | VM, Ubuntu |
| the undo-net timer of 37 copies `wg0.conf.good` back and restarts `wg-quick@wg0` | VM, Ubuntu (the file was back and the unit ran; the test tunnel itself did not pass traffic in the namespace, so the tunnel coming back is not shown) |
| the 37 VPN step (Step 2 of the WireGuard lab) | VM, Ubuntu: only `ufw allow in on wg0 ...` ran (Rule added). The tunnel, the ssh over it, the `ufw delete allow from ... proto tcp` of a rule with a comment, and this step's cancel did not run. Task L U1 shows the delete of a commented rule: `sudo ufw delete allow from 192.168.56.0/24 to any port 22 proto tcp` gives `Rule deleted` |
| an unreadable `RevokedKeys` file refuses public keys for every user | https://man.openbsd.org/sshd_config ("if this file is not readable, then public key authentication will be refused for all users"), read 22 December 2026 |
| a KMS key policy gives no access unless it says so; the account (root) statement keeps the key manageable when the named users or roles are deleted | https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html ("If you then delete that user, the key becomes unmanageable"), read 22 December 2026 |
| writing to a bucket with SSE-KMS needs `kms:GenerateDataKey` on the key, reading needs `kms:Decrypt` | https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html (Permissions), read 22 December 2026 |
| the quarantine table of 37 with the two `51820` lines loads, and `nft list` shows them | VM, Ubuntu, in a network namespace |
| `netplan try` pasted with the next line: the countdown runs in both cases until Enter is pressed (the test pressed it after 20 s); plain paste, the next line is lost; bracketed paste, it runs after `Configuration accepted.` | VM, Ubuntu, a real terminal (`ssh -tt`) |
| `IPV6=yes` in /etc/default/ufw: `sudo ufw reload` (or `ufw disable && ufw --force enable`) builds the ip6tables chains with policy DROP, but rules added while `IPV6=no` get no IPv6 twin until added again (`ufw allow 22/tcp`: `Skipping adding existing rule`, `Rule added (v6)`); `ufw --force enable` while active leaves ip6tables broken (`ERROR: problem running ip6tables`); the file itself says to disable and enable | VM, Ubuntu, ufw 0.36.2 (`labs/vm/runs/lockout3-20261222-230317`, `lockout3b-20261222-230340`) |
| `netplan try` reverts after 120 seconds unless confirmed | https://netplan.readthedocs.io/en/stable/netplan-try/ ("Defaults to 120 seconds"); VM countdown starts at 120 |
| the undo-net timer of 50 copies `/etc/network/interfaces` back and runs `ifreload -a`: the address went back | VM, Debian 12 with ifupdown2 3.0.0 |
| Rocky and Fedora: `adduser` is a link to `useradd`; `sudo adduser ops` asks nothing and leaves the password locked (`!!` / `!` in /etc/shadow); after `sudo passwd ops` (asks twice) and the `wheel` group, `sudo -v` as ops works | VM, Rocky 9.9 and Fedora 45 (`labs/vm/runs/lockout4-20261222-231533`) |
| an sshd drop-in does nothing until the reload: with `AllowGroups sshusers` written and the login not in the group, a new login works before the reload and is refused after it | VM, Ubuntu and Rocky (same run) |
| undo-net after a long edit: copy, arm, edit, `stop`, the `systemd-run` line again without the `cp`, `ifreload -a`; the timer still puts the state from before the edit back | VM, Debian 12, ifupdown2 (same run) |
| when `netplan try` reverts, the live address goes back but the edited YAML stays on disk; the next `netplan apply` and the next reboot use it; with the copy put back and applied, a reboot keeps the old address | VM, Ubuntu (same run, and `labs/vm/runs/lockout5-20261222-232112`: revert, reboot, copy back, reboot) |
| putting the netplan copy back as a normal user: `sudo cp -a /root/COPY/. /etc/netplan/`, `sudo cp /root/NAME.yaml /etc/netplan/` and a copy with another ending back to its full name restore the old files and `netplan get`; an added file stays until it is deleted; the folder without `/.` and a `.before` copy to the folder leave the bad file (exit 0); `sudo cp /root/*.yaml` fails, `/root` is 700 | VM, Ubuntu 24.04 (`labs/vm/runs/lockout6b-20261222-233449`) |
| `bind-address = 127.0.0.1,IP` listens on both | VM, MySQL 8.0.46 and MariaDB 10.11.14 (`ss -ltn`, `@@bind_address`); https://dev.mysql.com/doc/refman/8.0/en/server-system-variables.html ("As of MySQL 8.0.13, bind_address accepts ... a list of comma-separated values"); https://mariadb.com/kb/en/server-system-variables/ ("Starting with MariaDB 10.11, a comma-separated list of addresses to bind to can be given") |
| `pg_dumpall --globals-only` writes `CREATE ROLE postgres;` and `ALTER ROLE postgres WITH ... PASSWORD '...'`; the `grep -vE '^(CREATE|ALTER) ROLE postgres[ ;]'` filter keeps only the other roles; `umask 077` gives mode 600 | VM, PostgreSQL 16.16; https://www.postgresql.org/docs/current/app-pg-dumpall.html (`--no-role-passwords`: passwords are dumped by default) |
| `CONNECT` on a database is granted to PUBLIC by default | https://www.postgresql.org/docs/current/ddl-priv.html |
| `ssh-keygen -k` makes a new KRL; with `-u` keys are added to the existing one | https://man.openbsd.org/ssh-keygen |
| EC2 serial console access is set per account in each Region, and a Linux instance needs a password-based user to use it; AWS AMIs have none | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configure-access-to-serial-console.html |
| `bao token revoke -self` revokes the token in use | https://openbao.org/docs/commands/token/revoke/ |
