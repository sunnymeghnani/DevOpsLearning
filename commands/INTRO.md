# Command Decoder intro

A troubleshooting command is only useful if you know **what question it answers** and **what it cannot see**. `ping 8.8.8.8` answers "do packets get there and back?" and even prints an end-to-end loss figure, but it cannot tell you *where* packets are lost. `mtr 8.8.8.8` probes every hop, live, so the same three per cent loss becomes "loss starts at hop 2, my ISP's edge router". Each card below starts with the plainest command that answers its question, then decodes a fuller form flag by flag:

| Part of a card | What it gives you |
|---|---|
| **In one line** | the question the command answers |
| **Start with** | the plain form to run first, and how to read it |
| **Read the command** | a real invocation from this handbook, flag by flag |
| **What the output tells you** | the fields that matter and how to read them |
| **Why it is effective** | what it shows that the obvious alternative hides |
| **Compared with …** | the command people reach for first, what that one does show, and when it is enough |
| **Trap** | how the output can mislead you |
| **Next step** | where the answer sends you next |

**See it in a picture:** <a href="figures/linux-server.html" target="_blank" rel="noopener">Inside a Linux server</a> shows which part of the machine `df`, `free`, `top`, `ss`, `systemctl` and `journalctl` look at. Press a command or type one; it runs nothing. It is a second offline page: keep the `figures` folder beside `index.html`.

**How to read any command line:** `sudo ss -ltnp 'sport = :443' | grep -v 127.0.0.1`

| Piece | Role |
|---|---|
| `sudo` | run as root: needed here to see *which process* owns each socket |
| `ss` | the program (here: socket statistics) |
| `-ltnp` | short flags bundled: `-l` listening, `-t` TCP, `-n` numeric (no DNS lookups), `-p` show the process (the part that needs root) |
| `'sport = :443'` | an argument: the filter "source port 443", quoted so the shell passes it as one word |
| `| grep -v 127.0.0.1` | a pipe: the next program filters the output (drop lines bound to loopback only) |

On Alpine type `doas` where a command says `sudo`.

**Safety labels:** *read-only* commands only look. *Changes state* commands restart, delete, block or rewrite something: read the trap before running them on a real server, and prefer the lab from the Practice Arena. Nothing on this page was run on your machine; outputs are illustrative and use documentation addresses (192.0.2.x, 198.51.100.x, 203.0.113.x, example.com).

**Commands people reach for first, and what to use instead:**

| If you would reach for | Prefer | Because |
|---|---|---|
| `ping 8.8.8.8` | `mtr 8.8.8.8` | ping gives one end-to-end loss figure; mtr shows the hop where loss starts (it runs live: `q` quits) |
| `ping host` for "is the service up?" | `nc -zv -w 3 host 443`, `curl -v https://host` | ICMP is often blocked; the service lives on a TCP port and needs an HTTP answer; `-w 3` gives up after 3 s, not about two minutes (macOS: `-G 3`) |
| `netstat -tulpn` | `sudo ss -tulpn` | same letters and answer, faster, with filters (`'sport = :443'`); sudo fills the process column |
| `ifconfig` | `ip -br addr`, `ip route get IP` | shows every address and *which route and source IP* a packet will use |
| `nslookup name` | `dig name`, `dig @server name`, `resolvectl query name` | dig shows TTLs and status codes and can ask one server at a time |
| `curl https://site` | `curl -I https://site`, then `curl -v https://site` | `-I` shows the status line and headers; `-v` adds DNS, TCP connect and the TLS handshake |
| `top` | `top` first, then `vmstat 1`; `pidstat 1`, `iostat -xyz 1 3` (package `sysstat`) | vmstat separates CPU, I/O wait and swap; pidstat and iostat give per-process and per-disk numbers |
| `df -h` | `df -h` **and** `df -i`, then `sudo du -xh -d 1 / | sort -rh | head` | a disk can be full of inodes, and df alone does not say *what* is using space |
| `free -h` "free" column | `free -h` "available" column, `vmstat 1` si/so | Linux uses idle RAM as cache; "available" and swap activity show real pressure |
| `cat /var/log/syslog` | `sudo journalctl -u app` | filter by unit instead of scrolling; add `--since "10 min ago"`, `-p warning` (hide routine lines) or `-b` (this boot) |
| `docker ps` | `docker ps -a`, `docker inspect`, `docker logs --since 10m` | stopped containers, exit codes and recent logs are where crashes hide |
| `kubectl get pods` | `kubectl describe pod NAME`, then `kubectl events --for pod/NAME` | events show *why* (failed probes, pull errors, OOMKilled) |
| `systemctl status app` | `systemctl status app` **then** `sudo journalctl -u app -b` | status shows only the last few log lines |
