# 06 — Logs & Journal

Rule zero of troubleshooting: **read the logs before restarting anything.**

---

## 1. journalctl (systemd journal)

Start here: the failed service's state, then its own log.

```bash
systemctl status nginx                # state, PID and the newest log lines
sudo journalctl -u nginx -e           # this service's log, opened at the end
sudo journalctl -xeu nginx            # the same, with explanation lines (systemd's own hint after a failure)
```

- `systemctl status`: the `Active:` line says running, failed or auto-restart; the lines at the bottom are the newest log lines (run it with `sudo` if no log lines show).
- `-u nginx`: only this unit (service). `-e`: open at the end, where the newest lines are; it opens in a pager: arrows scroll, `q` quits.
- `-x`: adds an explanation under the messages that have one in systemd's catalog.
- `sudo`: a normal user who is not in the `adm`, `wheel` or `systemd-journal` group sees only their own messages.

More journalctl forms:

```bash
sudo journalctl -xe                   # the whole system's journal, at the end: when you do not know the unit
sudo journalctl -u nginx              # one service's whole log, oldest first
sudo journalctl -u nginx -f           # follow live (like tail -f)
sudo journalctl -u nginx --since "1 hour ago"
sudo journalctl -u nginx --since "2026-08-08 22:00" --until "2026-08-08 23:00"
sudo journalctl -p err -b             # only err+ severity, current boot
sudo journalctl -b -1                 # PREVIOUS boot (what happened before the crash/reboot?)
sudo journalctl -k                    # kernel messages only (≈ dmesg with timestamps)
sudo journalctl _PID=1234             # by PID
sudo journalctl -u app -o json-pretty # structured output
sudo journalctl -g "timeout|refused"  # grep within the journal
sudo journalctl --disk-usage          # journal size on disk
sudo journalctl --vacuum-size=500M    # shrink journal
sudo journalctl --list-boots          # boot history
```
Priorities for `-p`: emerg alert crit err warning notice info debug.

`journalctl -b -1` needs a kept journal (`/var/log/journal`); the stock Ubuntu, Debian, Rocky and Fedora images keep one. Where it is missing:
```bash
sudo mkdir -p /var/log/journal && sudo systemctl restart systemd-journald
```

## 2. dmesg (kernel ring buffer)

Start here: the newest kernel messages.

```bash
sudo dmesg -T | tail -50              # recent kernel events, newest last
```

- One line per kernel message. `-T` prints a date and time instead of seconds since boot (it can be off after a suspend).
- `sudo`: a normal user is refused on most systems ("Operation not permitted"); Rocky 9 is the exception.
- Alpine: `doas dmesg | tail -50` (BusyBox `dmesg` has no `-T`).
- On systemd systems `sudo journalctl -k` shows the same kernel messages from the journal (`-k -b -1`: the previous boot's).

More dmesg forms (BusyBox `dmesg` has no `-T`, `--level` or `-w`: on Alpine only the grep lines work, as `doas dmesg | grep ...`):

```bash
sudo dmesg -T                         # human timestamps
sudo dmesg -T --level=err,warn        # problems only
sudo dmesg -Tw                        # follow live
sudo dmesg -T | grep -iE "oom|kill"   # OOM killer evidence
sudo dmesg -T | grep -iE "i/o error|sd[a-z]|nvme|xvd"   # disk errors
sudo dmesg -T | grep -iE "link (up|down)|eth|ens"       # NIC flaps
sudo dmesg -T | grep -i segfault      # app crashes
```

## 3. Classic log files (/var/log)

| File (Debian/Ubuntu) | File (RHEL/CentOS) | Contents |
|---|---|---|
| /var/log/syslog | /var/log/messages | general system log |
| /var/log/auth.log | /var/log/secure | logins, sudo, sshd |
| /var/log/kern.log | (in messages) | kernel |
| /var/log/dpkg.log | /var/log/dnf.log, yum.log | package changes |
| /var/log/cloud-init.log, cloud-init-output.log | same | first-boot/user-data on cloud VMs |
| /var/log/nginx/{access,error}.log | same | web server |
| /var/log/audit/audit.log | same | auditd/SELinux denials |
| /var/log/btmp (`sudo lastb`) | same | FAILED logins |
| /var/log/wtmp (`last`) | same | login/reboot history |

A fresh Debian 12 or Fedora has no rsyslog, so `syslog`, `auth.log`, `messages` and `secure` are missing there:
use `sudo journalctl`. Alpine has only `/var/log/messages`.

## 4. Reading & watching logs

```bash
sudo tail -f /var/log/syslog                  # follow (Ubuntu; Rocky: /var/log/messages; fresh Debian, Fedora: sudo journalctl -f)
tail -F /var/log/app.log                      # -F survives rotation — use for long watches
tail -n 200 file.log                          # last 200 lines
less +F file.log                              # follow inside less; Ctrl-C to scroll, F to resume
less +G file.log                              # open at the END of a huge file
zless file.log.2.gz ; zgrep ERROR *.gz        # rotated compressed logs
sudo sh -c 'multitail /var/log/nginx/*.log'   # several at once (if installed)
```

### grep patterns that pull their weight
```bash
grep -i error app.log                         # case-insensitive
sudo grep -riE "error|fail|fatal|panic" /var/log/ # recursive multi-pattern
grep -v -e DEBUG -e healthcheck app.log       # filter noise OUT
grep -C 5 "OutOfMemory" app.log               # 5 lines of context around match
grep -c "500 " access.log                     # count occurrences
awk '$9>=500' access.log | tail               # nginx/apache: only 5xx lines
awk '{print $9}' access.log | sort | uniq -c | sort -rn    # status code histogram
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head   # top client IPs
```

## 5. Log rotation issues

```bash
cat /etc/logrotate.conf ; ls /etc/logrotate.d/
sudo logrotate -d /etc/logrotate.d/app        # DRY RUN — debug config
sudo logrotate -f /etc/logrotate.d/app        # force a rotation now
```
Classic failure: log rotated (moved) but app keeps writing to the old fd →
disk fills "invisibly" → see `lsof +L1` in [01-storage-disk.md](01-storage-disk.md).
Fix with `copytruncate` in logrotate config, or a postrotate reload signal.

## 6. Sending test messages & remote syslog

```bash
logger "test message from troubleshooting"    # writes into syslog — verify pipeline
logger -p local0.err -t myapp "test error"
grep -E "@|target" /etc/rsyslog.conf /etc/rsyslog.d/*   # where logs are forwarded
systemctl status rsyslog
```

## Where do I even look? (by symptom)

| Symptom | Look at |
|---|---|
| Service won't start | `sudo journalctl -xeu <svc>`, then the app's own log file |
| Box rebooted unexpectedly | `last -x reboot`, `sudo journalctl -b -1 -e`, `sudo dmesg` after boot |
| Process disappeared | `sudo dmesg -T | grep -i oom`, `sudo journalctl -u <svc>` |
| Login/ssh problems | `/var/log/auth.log` or `/var/log/secure`, `sudo lastb` |
| Disk/filesystem weirdness | `sudo dmesg -T | grep -iE "error|ext4|xfs"` |
| Cloud VM misconfigured at boot | `/var/log/cloud-init-output.log` |
| Cron job didn't run | `sudo journalctl -u cron -u crond` (as a file: `/var/log/syslog` on Ubuntu, `/var/log/cron` on Rocky) |
