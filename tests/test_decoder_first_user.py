"""Plain form first in the Command Decoder: the owner's rules (17 Dec 2026) for the cards in commands/*.md.

A card whose Read line carries flags shows the plainest form first in a "**Start with:**" pair; every command line
that needs root runs under sudo (PostgreSQL tools under `sudo -u postgres`; Docker gets one "docker group" note in
its family intro; Proxmox tools run as root on the node, no sudo); mtr is `mtr HOST` live first and `mtr -rwbc 100
HOST` for the ticket; no Prefer row trades a plain command for a flag-heavy one; no playbook variables; `sc.exe`, not
`sc`, in PowerShell; one Alpine line where an audit finding asks for it; card headings and Match: lines unchanged.

The rules run over GUARDED_CARDS: every family file (command_decoder.family_files) and INTRO.md, so a new family
file is guarded from its first commit. The heading snapshot runs over every family file as well.

What the rules read (places): the code spans of the Prefer tables ("If you would reach for | Prefer"), the
"**Start with:**" and "**Read the command:**" commands (found with command_decoder.labelled, as the build does, so
an indented or misspelt label is no pair), the Part-column spans that are whole commands, and the command lines of
fenced blocks (test_first_user.block_lines: prompts stripped, continuations joined, comments dropped). Prose, the
Because column and sample output are not read.

Pure tests: nothing from the handbook is executed. Run: python3 -m unittest tests.test_decoder_first_user -v
Plan: docs/superpowers/plans/2026-12-17-decoder-first-user.md (Task 2).
"""
import json
import re
import shlex
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import test_first_user as FU  # noqa: E402

cd, C, ROOT = FU.cd, FU.C, FU.ROOT

# every family file under commands/ (command_decoder.family_files, so a new family is guarded from its first commit)
# plus INTRO.md: 17 families and the intro (the plan said 18 families; there are 17)
GUARDED_CARDS: list[str] = ["INTRO.md", *cd.family_files(str(ROOT))]
# (file, card name) -> why a Read line of weight >= 2 needs no Start-with pair (it is already the plainest safe form)
READ_STANDS: dict[tuple[str, str], str] = {
    ("network.md", "nc"): "nc -zv -w 3 is the plainest form that answers: without -z nc waits for input, without -v it "
                          "prints nothing, without -w 3 a filtered port hangs for about two minutes (audit A: fine)",
    ("network.md", "socat"): "the echo pipe is how a command reaches HAProxy's socket; run bare, socat sits waiting for "
                             "input, so there is no plainer form that prints an answer (audit A F20)",
    ("dns-web-tls.md", "openssl verify / req / genpkey"):
        "a private CA has an intermediate: without -untrusted int.crt verify fails with error 20 even for a good "
        "certificate, and without -CAfile it checks against the system store, not the private root; no plainer "
        "form gives the right answer (audit A: fine)",
    ("dns-web-tls.md", "haproxy -c / caddy validate"):
        "haproxy has no default configuration path: -c (check) and -f FILE are both needed for any check, so the "
        "Read line is already the plainest form (audit A: fine)",
    ("processes-cpu-memory.md", "turbostat / cpupower"):
        "plain `sudo turbostat` prints a long hardware description, then dozens of columns for every CPU; --quiet and "
        "--show with four columns are what make the answer (busy, clock, temperature, watts) readable, and --interval "
        "5 keeps it to one line every 5 s (audit B F10: keep the flags, add sudo)",
    ("processes-cpu-memory.md", "ltrace"):
        "each flag is part of the one measurement: without -e getaddrinfo ltrace prints every library call curl makes, "
        "without -T there is no time, -f follows the threads and children where the lookup may run, and -so /dev/null "
        "keeps curl's own output out of the trace (audit B: fine)",
    ("more-linux-tools.md", "gdb"):
        "plain `sudo gdb -p 1234` opens gdb's own prompt and leaves every thread stopped until you type the "
        "right commands; -batch -ex \"thread apply all bt\" prints the stacks and detaches by itself, so it is the "
        "safest form for a beginner (audit B F61: keep the flags, add sudo)",
    ("more-apps-and-services.md", "zabbix_get"):
        "-s (which agent) and -k (which item) are both required: zabbix_get has no form without them, so the Read "
        "line is already the plainest one that asks an agent anything (audit C: fine)",
    ("docker-and-containers.md", "docker inspect"):
        "plain `docker inspect c1` prints hundreds of lines of JSON, Config.Env with its passwords and tokens included "
        "(the card's Trap: never paste it whole); the --format template is the plainest safe form that answers 'how "
        "did it end, and was it OOM' (audit D: fine)",
    ("more-apps-and-services.md", "pwgen"):
        "every plainer form prints the secret on the screen (scrollback, screen sharing, terminal logs); $( ) is "
        "what keeps it off, -s and the length are what make it a secret, -N 1 makes it one value (audit C: fine)",
    ("kubernetes.md", "kubectl run"):
        "each flag is part of a disposable in-cluster client: --rm deletes the pod on exit, -it shows its answer, "
        "--restart=Never makes it one-shot, --image picks the tool, -n the namespace whose policies apply, -T 3 stops a "
        "silent hang; dropping any leaves a pod behind, prints nothing, or tests from the wrong place (audit D: fine)",
    ("kubernetes.md", "kubectl debug"):
        "an ephemeral container needs --image (debug has no default toolbox), -it gives the shell to work in, and "
        "--target is what lets ps see the app's processes, the card's point; -n NS is the pod's namespace "
        "(audit D: fine, every flag needed and explained)",
    ("kubernetes.md", "kubectl create"):
        "every plainer form creates a real object: --dry-run=client -o yaml is what makes it print a skeleton and "
        "change nothing (the safe form); --replicas and --port are the fields the card teaches, and kubectl expose "
        "reads the port later (audit D: fine)",
    # cloud-iac-cicd.md (batch 14): the AWS cards audit D left "fine" because their options are required or are the
    # answer (F53 note), and the global-options card whose options are its subject
    ("cloud-iac-cicd.md", "aws cloudtrail"):
        "--lookup-attributes names the resource the card asks about and --max-results keeps the answer to the newest "
        "events (lookups are throttled at about two a second); without --query each event carries its whole "
        "CloudTrailEvent JSON as one escaped string. Each option has a row (audit D: fine, F53 note)",
    ("cloud-iac-cicd.md", "aws ce"):
        "get-cost-and-usage requires --time-period, --granularity and --metrics; --group-by is what turns one total "
        "into 'where' (per service); --query/--output text make one line per service. Every request is billed, so "
        "one right call beats trial and error (audit D: fine, F53 note: the options are required)",
    ("cloud-iac-cicd.md", "aws iam"):
        "simulate-principal-policy requires --policy-source-arn and --action-names; --resource-arns makes it test the "
        "exact object instead of `*`; --query/--output table keep action and verdict out of a long JSON (audit D: "
        "fine, F53 note: the options are required or are the answer)",
    ("cloud-iac-cicd.md", "aws rds"):
        "--source-identifier picks the one instance and needs --source-type beside it; --duration covers the "
        "incident window (the default is one hour); --query/--output text make one line per event (audit D: fine, "
        "F53 note: the options are required or are the answer)",
    ("cloud-iac-cicd.md", "aws"):
        "the card is about the global options: --endpoint-url is what sends the call to MinIO instead of AWS, and "
        "--region signs it for MinIO's region; without them the same `s3 ls` asks AWS for another bucket, so no "
        "plainer form answers (audit D: fine)",
    # windows-and-macos.md (batch 15): macOS tools whose options are the answer
    ("windows-and-macos.md", "log show / log stream"):
        "bare `log show` prints the whole unified log, hundreds of thousands of lines an hour; --last bounds the "
        "window and --predicate picks the one daemon, so no plainer form answers (audit E: the form is the right "
        "minimum, E25 changed only the predicate to BEGINSWITH)",
    ("windows-and-macos.md", "fs_usage / mdutil"):
        "bare `sudo fs_usage` traces every file system call of every process, thousands of lines a second, until "
        "Ctrl-C; -f diskio keeps the disk I/O the card asks about, -t 10 stops it by itself, -w keeps paths and "
        "process names whole (audit E31: keep the flags, add sudo)",
    ("windows-and-macos.md", "spctl / xattr"):
        "-a is the assessment itself (spctl has no default action) and -vv is what prints the verdict's source and "
        "signer, the card's answer; both have a row and the line is read-only (audit E: fine)",
}
# (file, card name, Start command) -> why a Start may be heavier than its Read line, or carry a pipe the Read has not
# (Ruling 15): the Read changes state and the Start is its read-only check or dry run, so the reader looks before
# the change; the weight rule would otherwise push the check below the change or drop it
CHECK_FIRST: dict[tuple[str, str, str], str] = {
    ("disk-and-storage.md", "dd", "df -h /data"):
        "dd writes a 1 GiB file to /data (the Read line); df -h /data is the read-only look first: which filesystem "
        "the test lands on and whether 1 GiB fits (the fio card's Start does the same for /var/tmp)",
    ("disk-and-storage.md", "growpart / resize2fs / xfs_growfs", "sudo growpart --dry-run /dev/nvme0n1 1"):
        "growpart moves the partition's end (the Read line); --dry-run is the same call changing nothing, and prints "
        "the CHANGE line or NOCHANGE first (audit B, Ruling 15)",
    ("services-logs-boot.md", "systemctl reload", "sudo nginx -t"):
        "reload makes the running daemon read its config (the Read line); nginx -t is the config test the card's "
        "Trap says to run first, read-only, so a broken file never reaches the reload (Task 8 item 10)",
    ("services-logs-boot.md", "lsmod / modprobe / modinfo", "lsmod | grep br_netfilter"):
        "modprobe loads a module (the Read line); lsmod | grep is the read-only check whether it is loaded already "
        "(a br_netfilter line, and the bridge line that names it, or nothing); plain lsmod lists every module and "
        "leaves the reader to search (audit B F55)",
    ("users-permissions-ssh.md", "ssh-copy-id / ssh-keyscan",
     "ssh-copy-id -n -i ~/.ssh/id_ed25519.pub deploy@10.0.1.10"):
        "ssh-copy-id appends to the server's authorized_keys (the Read line); -n is its dry run and -i names the one "
        "key the Read line installs, so the reader sees exactly that key before it is added (Ruling 13 revisited)",
    ("dns-web-tls.md", "certbot certonly / delete / --apache",
     "sudo certbot certonly --apache --dry-run --cert-name app.example.com -d app.example.com -d shop.example.com"):
        "the Read line issues a real certificate and edits the vhosts (rate-limited); --dry-run is its rehearsal against "
        "the staging CA with the same plugin, lineage and names, saving no certificate; certonly is needed because "
        "--dry-run works only with certonly and renew (the Trap's 'rehearse with --dry-run'; 17a review)",
    ("packages-and-supply-chain.md", "apt install / remove / purge", "apt-get -s install nginx"):
        "install changes packages and starts services (the Read line); -s prints the same plan (NEW, REMOVED, the "
        "summary) and changes nothing, needing no root; the version alone is the apt-cache policy card above",
}
# (file, card name, Start or Read command) -> why a card that changes state may lead with this command (final review,
# decoder M12). Everywhere else the first command on such a card is a read-only look.
LOOK_FIRST_STANDS: dict[tuple[str, str, str], str] = {
    # Ruling 23 (first-user ledger): the Start stays the card's own tool in its simplest form when that form is harmless
    ("docker-and-containers.md", "docker run", "docker run --rm hello-world"):
        "Ruling 23: a throwaway container that --rm deletes, with no port, volume or name; it leaves only a tiny image",
    ("docker-and-containers.md", "docker build", "docker build -t shop-api:dev ."):
        "Ruling 23: it makes a local image under a dev tag; no container is started, replaced or restarted",
    ("packages-and-supply-chain.md", "apt update / upgrade", "sudo apt update"):
        "Ruling 23: it refreshes the package lists and installs nothing; the reading line says so",
    ("services-logs-boot.md", "logger", "logger -t myapp hello"):
        "Ruling 23: it adds one log line under a made-up tag, and the reading line shows how to find it",
    ("text-and-files.md", "tee", "df -h | tee disk.txt"):
        "Ruling 23: it writes one file in the current directory, and the reading line says a file of that name is "
        "overwritten; `ls` would not teach tee",
    ("text-and-files.md", "tar", "tar -czf profile-d.tgz /etc/profile.d"):
        "Ruling 23: it writes one small archive in the current directory and only reads /etc/profile.d",
    ("text-and-files.md", "gzip / gunzip", "gzip -k big.log"):
        "Ruling 23: -k keeps the original and writes a new file beside it; the reading line says what happens without -k",
    ("cloud-iac-cicd.md", "terraform init", "terraform init"):
        "Ruling 23: it prepares the current directory (.terraform/, the lock file) and changes no infrastructure",
    ("databases-backup-observability.md", "pg_basebackup",
     "sudo -u postgres pg_basebackup -D /srv/basebackup/base1 -P"):
        "Ruling 23: it writes a new copy and refuses a directory that is not empty; the running cluster is only read",
    ("databases-backup-observability.md", "pgbench", "pgbench -h 127.0.0.1 -U app -i benchdb"):
        "Ruling 23: it fills a scratch database made for it; the reading line says -i drops and recreates the "
        "pgbench_* tables, so a scratch database only",
    # other Starts that write something small
    ("services-logs-boot.md", "systemd-run", "sudo systemd-run --unit=hello /usr/bin/touch /var/tmp/hello"):
        "a harmless touch whose reading line says how to remove the file (decoder ledger, Task 8); the Read line arms "
        "a firewall timer, so practising the tool on an empty file is the safer first step",
    ("docker-and-containers.md", "docker login", "docker login harbor.example.com"):
        "logging in is the card's question (are these credentials accepted?) and no read-only form asks it; the "
        "interactive form keeps the secret out of the shell history (no ledger ruling: accepted by the final review)",
    ("text-and-files.md", "mktemp / basename", "mktemp"):
        "it makes one new empty file under a name nothing else has, so it cannot overwrite anything, and there is "
        "nothing to look at first (no ledger ruling: accepted in this wave)",
    ("shell-basics.md", "script / nano", "script"):
        "it writes one log file in the current directory, and the reading line names it; recording is the card's "
        "point (no ledger ruling: accepted in this wave)",
    # cards without a Start whose Read line is already the careful form
    ("users-permissions-ssh.md", "sudoedit", "sudoedit /etc/apache2/ports.conf"):
        "it opens the file in an editor and changes nothing until you save; leaving without saving is the read-only look",
    ("more-apps-and-services.md", "vim", "vim sleeper.yaml"):
        "it opens the file and changes nothing until :w; the card teaches :q! (quit without saving)",
    ("shell-basics.md", "export / unset / printenv / source", "export KUBECONFIG=~/.kube/config:~/.kube/lab.config"):
        "it changes only this shell and what it starts, and closing the shell undoes it; nothing on the host changes",
    ("docker-and-containers.md", "docker pull / docker push", "docker pull harbor.example.com/shop/api:1.4.2"):
        "a pull only downloads: no running container changes; reproducing the deploy's own error is the card's point",
    ("kubernetes.md", "kubectl create", "kubectl create deployment web --image=nginx:1.27 --replicas=3 --port=80 "
                                        "--dry-run=client -o yaml"):
        "--dry-run=client prints the YAML and creates nothing (see READ_STANDS)",
    ("kubernetes.md", "kubectl run", "kubectl -n shop run np-test --rm -it --restart=Never --image=busybox:1.36 "
                                     "-- wget -qO- -T 3 http://api:8000/healthz"):
        "a disposable pod that --rm deletes on exit: the whole line is the test (see READ_STANDS)",
    ("kubernetes.md", "kubectl debug", "kubectl -n NS debug -it POD --image=nicolaka/netshoot --target=api"):
        "NS and POD are placeholders, so it cannot run as pasted; the added container leaves the app's own untouched, "
        "and the Safety line says it stays listed until the pod is deleted (see READ_STANDS)",
}
# an "Alpine: ..." line, an "Alpine (…)" or "On Alpine …:" clause, or a doas line. Loose: any ":" or "(" later on the line counts
ALPINE_LINE_RE = r"Alpine\b[^|\n]*[:(]|doas "
# (file, text of the row's first cell) -> why a Prefer row the row rule flags is right
ROW_STANDS: dict[tuple[str, str], str] = {
    ("network.md", '`ping host` to ask "is the service up?"'):
        "nc -zv -w 3 is the nc card's own Read line and its plainest form: -z and -v are needed for any answer, -w 3 "
        "stops a two-minute hang on a filtered port (audit A: fine; READ_STANDS has the card)",
    ("INTRO.md", '`ping host` for "is the service up?"'):
        "the same row and command as in network.md above: without -w 3 a filtered port hangs for two minutes",
    ("more-apps-and-services.md", "`telnet AGENT 10050`"):
        "zabbix_get needs -s (the agent) and -k (the item) for any answer; there is no plainer zabbix_get, and the "
        "plainer port test (nc -zv) is what the row argues against (audit C: fine; READ_STANDS has the card)",
    ("kubernetes.md", "`curl` from the node to test the app"):
        "a test from inside the cluster needs a disposable pod, and each flag of kubectl run is needed for it; the row "
        "now uses the kubectl run card's own form and points at it, where every flag has a row (audit D F24: keep, "
        "align with the card; READ_STANDS has the card)",
    ("kubernetes.md", "`kubectl exec` into a distroless image"):
        "the kubectl debug card's own form: a debug container needs --image, -it is the shell, --target shows the app's "
        "processes; there is no plainer kubectl debug that adds tools (audit D: fine; READ_STANDS has the card)",
    ("cloud-iac-cicd.md", "`ansible-playbook site.yml`"):
        "the plain run is the dangerous form (it changes every host at once); --check --diff --limit are the safety "
        "net, not output shaping, and each has a row on the ansible-playbook card, whose Start is --list-hosts "
        "(audit D: fine)",
    ("cloud-iac-cicd.md", '`aws s3 ls` for "the backup is gone"'):
        "list-object-versions requires --bucket (F48: the row failed without it) and --prefix keeps the answer to the "
        "one key; no plainer call shows versions and delete markers; the s3 card starts with `aws s3 ls` (audit D F48)",
    ("cloud-iac-cicd.md", "`git rm` of a leaked secret"):
        "filter-repo has no plainer form that removes a file from history: --path selects it and --invert-paths makes "
        "the selection a deletion; the row's point is rotation first (audit D: fine)",
}
# (file, card name or "" for the intro, command as places() gives it) -> why a line the sudo rule (or the postgres
# rule) flags is right as written; keyed per card, so the same words on another card are checked again
ALLOWED_SUDO: dict[tuple[str, str, str], str] = {
    ("network.md", "traceroute / tracepath", "traceroute -T"):
        "the traceroute Safety line names the option that needs root, and says so; the runnable form in the table is "
        "`sudo traceroute -T -p 443 host`",
    ("network.md", "tailscale / netbird", "wg show"):
        "names plain WireGuard's view in the tailscale card's Compared-with label and text ('`wg show` is the tool "
        "for plain WireGuard'), not a line to run on a mesh client; the wg card's runnable lines say `sudo wg show`",
    ("network.md", "wg / wg-quick", "wg show"):
        "names the read-only subcommand in the wg Safety line, which says it needs root ('`wg show` is read-only "
        "(needs root)'); the card's runnable lines say `sudo wg show`",
    ("network.md", "wg / wg-quick", "wg set"):
        "names the subcommand in the wg Safety line and Trap ('`wg set` changes are lost'); no line to run (it needs "
        "a peer key), the table rows give the full form",
    ("network.md", "wg / wg-quick", "wg-quick up/down"):
        "the wg Safety line names the two subcommands to mark them as changing state; not runnable as written "
        "('up/down'); the table row has `sudo wg-quick up wg0`",
    ("network.md", "wg / wg-quick", "wg-quick down"):
        "the wg Trap names the event that drops `wg set` changes ('lost at `wg-quick down` or reboot'), not a line to"
        " run; the table row has the sudo form",
    ("firewall-and-intrusion.md", "iptables-nft / iptables-legacy / ip6tables", "iptables -L"):
        "names the bare listing (the card's 'Instead of:') as the view that misses legacy rules, twice: in the Start "
        "reading line ('a rule set that `iptables -L` on nf_tables never shows') and the output text ('neither "
        "`iptables -L` nor `sudo nft list ruleset` shows'); a named view, not a line to run (without root it prints "
        "only a permission error); every runnable line of the card says sudo",
    ("firewall-and-intrusion.md", "iptables-nft / iptables-legacy / ip6tables", "iptables-legacy tables present"):
        "the warning text iptables-nft prints, quoted in the Compared-with line; not a command",
    ("processes-cpu-memory.md", "perf top / perf stat", "perf stat"):
        "names the subcommand in the perf top card's In one line and output text ('In `perf stat`, ...'); the "
        "runnable table rows say `sudo perf stat`",
    ("disk-and-storage.md", "nvme", "nvme smart-log"):
        "names the subcommand in the nvme card's In one line; not runnable as written (no device); the Read line and "
        "the smartctl Next step say `sudo nvme smart-log /dev/nvme0`",
    ("disk-and-storage.md", "fdisk / parted / sgdisk", "parted -s"):
        "names the scripted mode in the fdisk/parted card's In one line ('`parted -s` and `sgdisk` change it from "
        "scripts'); not runnable as written (no disk); the table row has the sudo form",
    ("disk-and-storage.md", "mdadm", "mdadm --create"):
        "named in a warning in the mdadm Trap (it can destroy an array's metadata), not a line to run",
    ("disk-and-storage.md", "du / ncdu", "journalctl --vacuum-size"):
        "names the cleanup that fits a full /var/log/journal in the du card's Next step; not runnable as written (no "
        "size) and it deletes journal files, so no copyable line",
    ("disk-and-storage.md", "exportfs / nfsstat", "exportfs -ra"):
        "names the changing form in the exportfs card's Safety, In one line, Compared-with and Trap (what an edit "
        "needs, what it does to clients); the table row says `sudo exportfs -ra`",
    ("services-logs-boot.md", "systemctl edit / revert", "systemctl edit"):
        "names the subcommand the edit card is about, in its In one line; the runnable lines (Prefer row, Read line, "
        "Next steps with a unit) say `sudo systemctl edit`",
    ("services-logs-boot.md", "systemctl daemon-reload", "systemctl edit"):
        "names the subcommand in the daemon-reload card's 'not needed after' cell, beside `enable` and `disable` "
        "('they reload for you'); not runnable (no unit)",
    ("services-logs-boot.md", "systemctl reset-failed", "systemctl edit"):
        "names the usual fix in the reset-failed Next step ('often `systemctl edit`'); not runnable (no unit); the "
        "edit card's lines say `sudo systemctl edit`",
    ("services-logs-boot.md", "systemctl daemon-reload", "systemctl reload"):
        "names the other command in the daemon-reload card's Compared-with ('`systemctl reload` is different again');"
        " not runnable (no unit); the reload card's lines say sudo",
    ("services-logs-boot.md", "systemctl reset-failed", "systemctl start"):
        "names the command that printed the first sample line in the reset-failed card's output text; the runnable "
        "Next step says `sudo systemctl start UNIT`",
    ("services-logs-boot.md", "dmesg", "dmesg -c"):
        "named in a warning in the dmesg Trap (it clears the buffer for everyone), not a line to run",
    ("services-logs-boot.md", "reboot / shutdown", "shutdown /r /o /t 0"):
        "the Windows row of the reboot card, labelled 'Windows, elevated': it runs in an Administrator prompt, where "
        "there is no sudo (Linux rows say `sudo shutdown`)",
    ("databases-backup-observability.md", "", "pg_dump"):
        "names the tool in a Prefer row, beside pgBackRest and XtraBackup (no database, not a line to run); the "
        "pg_dump card's lines say `sudo -u postgres pg_dump`",
    ("databases-backup-observability.md", "", "pg_basebackup -X stream"):
        "names the tool and its WAL method in a Prefer row (no target directory, not a line to run); the "
        "pg_basebackup card's lines say `sudo -u postgres`",
    ("databases-backup-observability.md", "restic backup / forget", "restic restore / check"):
        "names a card ('→ the `restic restore / check` card') in the restic backup Next step, not a line to run (the "
        "'/' is the card name's separator, not a path)",
    ("docker-and-containers.md", "docker build", "apt-get update"):
        "names the Dockerfile RUN step whose cached layer goes stale, in the docker build card's Why; it runs inside "
        "the build as the image's user, not on the host",
    ("kubernetes.md", "kubeadm certs", "kubeadm certs check-expiration"):
        "names the subcommand in the kubeadm certs card's In one line; the runnable lines (Prefer row, Start, Read, "
        "kubectl config Next step) say `sudo kubeadm certs check-expiration`",
    ("kubernetes.md", "kubeadm certs", "kubeadm certs renew"):
        "names the subcommand in the kubeadm certs card's In one line; the runnable Next step says `sudo kubeadm "
        "certs renew all`",
    ("kubernetes.md", "kubeadm certs", "kubeadm upgrade apply"):
        "names the subcommand in the kubeadm certs Trap ('renews everything'); not runnable as written (no version); "
        "the kubeadm upgrade card's Read line says `sudo kubeadm upgrade apply`",
    ("kubernetes.md", "kubeadm upgrade", "kubeadm upgrade plan"):
        "names the subcommand in the kubeadm upgrade card's In one line; the Start line says `sudo kubeadm upgrade "
        "plan`",
    ("kubernetes.md", "kubeadm upgrade", "kubeadm can upgrade only 1 minor version at a time"):
        "the error message kubeadm prints, quoted in the kubeadm upgrade Trap; not a command",
    ("kubernetes.md", "kubeadm token / join", "kubeadm token create --print-join-command"):
        "names the command in the kubeadm token card's In one line; the Read line says `sudo kubeadm token create "
        "--ttl 2m --print-join-command`",
    ("kubernetes.md", "kubeadm token / join", "kubeadm join"):
        "names the line token create prints, in the kubeadm token card's In one line; the output text says to run it "
        "as root on the new machine",
    ("kubernetes.md", "kubeadm", "kubeadm init"):
        "names the subcommand in the kubeadm card's In one line; the Read line says `sudo kubeadm init`",
    ("kubernetes.md", "kubeadm", "kubeadm reset"):
        "names the subcommand in the kubeadm card's In one line (it wipes a node); the runnable line, with sudo and "
        "its warning, is in the kubeadm token Trap",
    ("kubernetes.md", "kubeadm", "kubeadm join …"):
        "names the line init prints for the workers, in the kubeadm card's output text; not runnable as written ('…')",
    ("kubernetes.md", "kubeadm", "kubeadm certs"):
        "names the kubeadm certs card in the kubeadm card's Why, not a line to run",
    ("databases-backup-observability.md", "restic backup / forget", "restic / borg"):
        "names a card ('→ the `restic / borg` card') in the restic backup Next step, not a line to run (the '/' is "
        "the card name's separator, not a path)",
    ("databases-backup-observability.md", "restic restore / check", "restic / borg"):
        "names a card ('(the `restic / borg` card)') in the restic restore Next step, not a line to run (the '/' is "
        "the card name's separator)",
    ("cloud-iac-cicd.md", "ansible", "ss -p"):
        "named in the ansible card's -b row to say why -b is there ('`ss -p` needs it to name processes'): -b gives "
        "that root on the targets; not a line to run here",
    ("windows-and-macos.md", "log show / log stream", "journalctl -f"):
        "names the Linux twin in the macOS log card's In one line ('like `journalctl -f`'), not a line to run on a "
        "Mac",
    ("windows-and-macos.md", "brew / softwareupdate / pkgutil / xcode-select", "softwareupdate -i -a"):
        "named in a warning, not a line to run: the brew/softwareupdate Trap says it can restart a build agent "
        "mid-job; the runnable row and Safety line say `sudo softwareupdate -i -a`",
    ("windows-and-macos.md", "bcdedit / msconfig", "shutdown /r /o /t 0"):
        "the Windows restart into Recovery in the bcdedit card: it runs in an elevated prompt (the card's Safety "
        "line), and these cards use no sudo on Windows (family intro)",
    ("windows-and-macos.md", "sample / spindump", "lsof -p 1234"):
        "the sample card's hung app is your own process, and macOS lsof -p on your own process needs no root (the "
        "lsof root rule is written for Linux sockets); the same line's fs_usage has sudo",
}
# (file, card name) -> the audit finding that asks for an Alpine line; the card must contain "Alpine"
ALPINE_CARDS: dict[tuple[str, str], str] = {
    ("network.md", "ping"): "A F13: BusyBox ping has no -M",
    ("network.md", "traceroute / tracepath"): "A F14: BusyBox traceroute has no -T",
    ("network.md", "ip addr"): "A F30: BusyBox ip has no -br or -s",
    ("network.md", "ss"): "A F17: ss is the package iproute2-ss",
    ("network.md", "nc"): "A F18: BusyBox nc prints 'open', and nothing for a closed port (a filtered one: 'timed out')",
    ("dns-web-tls.md", "curl"): "A F5: no curl on Alpine (doas apk add curl)",
    ("users-permissions-ssh.md", "last / lastb / lastlog"): "A F51 and facts.md: BusyBox last takes no options at "
                                                             "all; use plain last",
    ("users-permissions-ssh.md", "ssh"): "A F41: Alpine has no journal; sshd normally logs to /var/log/messages "
                                                  "(through syslog; facts-verify row 26, VM)",
    ("users-permissions-ssh.md", "getfacl / setfacl"): "A F45: acl is a package on Alpine too (doas apk add acl)",
    ("users-permissions-ssh.md", "getenforce / setenforce / setsebool"): "A F46 and availability.tsv: the SELinux "
                                                                          "tools are not installed on Alpine (package "
                                                                          "libselinux-utils)",
    ("users-permissions-ssh.md", "useradd / adduser"): "availability.tsv (no finding): useradd is the package shadow "
                                                        "on Alpine; BusyBox has adduser only",
    ("processes-cpu-memory.md", "top / htop"): "B F6 and facts.md: BusyBox top has no -o; its header says CPU:, not "
                                               "%Cpu(s)",
    ("processes-cpu-memory.md", "ps"): "B F7 and facts.md: BusyBox ps aux is plain ps (PID USER TIME COMMAND), no "
                                       "--sort, no -p",
    ("processes-cpu-memory.md", "pstree"): "B G1, facts-verify row 36 (VM): BusyBox pstree takes only -p",
    ("processes-cpu-memory.md", "lsof"): "B F13 and facts.md: BusyBox lsof ignores -i and lists open files "
                                         "anyway: no port filter",
    ("processes-cpu-memory.md", "kill / killall"): "facts.md (B F7): its Start line `ps -p PID` fails on Alpine, "
                                                   "BusyBox ps has no -p",
    ("processes-cpu-memory.md", "taskset / renice"): "facts.md (B F7): its Start line `ps -o … -p 1234` fails on "
                                                     "Alpine, BusyBox ps has no -p",
    ("disk-and-storage.md", "df"): "B F20 and facts.md: BusyBox df has no -x ('unrecognized option: x')",
    ("disk-and-storage.md", "du / ncdu"): "B F21 and facts.md: BusyBox du has -d 1 but no --max-depth; BusyBox find "
                                          "-size has no G unit (the card's Compared-with)",
    ("disk-and-storage.md", "lsblk / blkid"): "B F26 and availability.tsv: lsblk is the package lsblk on Alpine",
    ("disk-and-storage.md", "findmnt"): "B G1 and facts.md: BusyBox dmesg has no -T (the card's Next step)",
    ("disk-and-storage.md", "fuser"): "B F23 and facts.md: BusyBox fuser has no -v; fuser -m prints PIDs only",
    ("disk-and-storage.md", "iostat"): "B G1, facts-verify row 46 (VM): BusyBox iostat has no -x",
    ("disk-and-storage.md", "swapon / swapoff / mkswap"): "B F37, facts-verify row 47 (VM): BusyBox swapon has no "
                                                          "--show; /proc/swaps is readable on all five",
    ("services-logs-boot.md", "journalctl"): "facts.md (Task 1 table, journal_persistent): Alpine has no journald; "
                                             "logs normally go to /var/log/messages, root:wheel 0640 (facts-verify "
                                             "row 26, VM): the card reads it with doas",
    ("services-logs-boot.md", "dmesg"): "B F44, G1 and facts.md: BusyBox dmesg has no -T and no --level",
    ("services-logs-boot.md", "reboot / shutdown"): "B F60 and facts.md: Alpine has no shutdown; reboot and poweroff "
                                                    "are there",
    ("services-logs-boot.md", "uname / lsb_release / hostnamectl / hostname"): "availability.tsv: no hostnamectl on "
                                                                               "Alpine (the card's Start line)",
    ("services-logs-boot.md", "systemd-detect-virt / dmidecode / lspci / sensors / ipmitool"):
        "availability.tsv: no systemd-detect-virt on Alpine (the card's Start line)",
    ("text-and-files.md", "zgrep / zcat"): "facts.md (C F3): BusyBox zcat -f rejects plain files; zgrep is the package "
                                           "gzip",
    ("text-and-files.md", "less"): "C F8 and facts.md: BusyBox less has no +F or +G (it opens them as file names)",
    ("text-and-files.md", "jq / yq"): "C F10 and availability.tsv: jq is a package on Debian 12 and Alpine (the Start "
                                      "line)",
    ("text-and-files.md", "column / paste / numfmt"): "C F12 and facts.md: BusyBox find has no -printf; numfmt and "
                                                      "column are packages on Alpine",
    ("text-and-files.md", "find"): "C F13 and facts.md: BusyBox find -size knows only c and k, no -printf or -newermt",
    ("text-and-files.md", "ls"): "C F14 and facts.md: BusyBox ls has no --time-style; --full-time works",
    ("text-and-files.md", "tar"): "C F18 and facts.md: BusyBox tar has no --zstd",
    ("text-and-files.md", "rsync"): "C F20 and availability.tsv: rsync is a package on Debian 12 and Alpine",
    ("text-and-files.md", "date"): "C F21 and facts.md: BusyBox date -d takes absolute times only (@EPOCH works)",
    ("text-and-files.md", "mktemp / basename"): "C F22 and facts.md: BusyBox mktemp needs six X",
    ("text-and-files.md", "tee"): "availability.tsv: ss is the package iproute2-ss on Alpine (the card's Read line "
                                  "feeds sudo ss -tulpn into tee; Task 9 minor)",
    ("shell-basics.md", "cd / pwd / type / which / history"): "Task 9 dispatch (Ruling 9), facts-verify row 80 (VM): "
                                                              "BusyBox ash type -a prints bare paths; which -a works",
    ("shell-basics.md", "set -euo pipefail / trap / exit"): "C F29, facts-verify row 81 (VM): dash has no pipefail and "
                                                            "no ERR trap; BusyBox ash has both; bash is a package",
    ("shell-basics.md", "python3"): "availability.tsv: python3 is a package on Alpine (the card's Start and Read lines)",
    ("shell-basics.md", "script / nano"): "availability.tsv: script is the package util-linux-misc and nano the "
                                          "package nano on Alpine (the card's Start line)",
    ("shell-basics.md", "bash / sh"): "availability.tsv (C F30): bash is the package bash on Alpine; sh is BusyBox ash",
    ("packages-and-supply-chain.md", "apt / apt-get"): "C2 and Ruling 4: no apk or dnf first-day card; the apt card "
                                                       "carries the one Alpine/dnf line (doas apk update, apk list "
                                                       "--upgradable, apk info -W)",
    ("packages-and-supply-chain.md", "apt install / remove / purge"): "C F33: its Next step gives the other "
                                                                      "families' install line, Alpine `doas apk add "
                                                                      "nginx`",
    ("docker-and-containers.md", "nsenter / unshare"): "availability.tsv (D F3): its Start line runs the host's ss, the "
                                                        "package iproute2-ss on Alpine; BusyBox nsenter takes the same "
                                                        "flags (facts.md)",
    ("docker-and-containers.md", "ctr / nerdctl"): "availability.tsv: ctr is the package containerd-ctr on Alpine (the "
                                                    "card's Start line names it)",
    ("more-apps-and-services.md", "postconf / postmap"): "C F44, facts-verify row 95 (aports APKBUILD): Alpine's "
                                                         "Postfix is built without hash: tables, default type lmdb",
    ("kubernetes.md", "k3s"): "availability.tsv: k3s is a package on Alpine, which has OpenRC, not systemd: the card's "
                              "`sudo systemctl stop k3s` is `doas rc-service k3s stop` there",
}
# (file, command as places() gives it) -> why a variable the rule flags is right (the row teaches the variable)
VARIABLE_STANDS: dict[tuple[str, str], str] = {
    ("shell-basics.md", '"$PW"'): "the Prefer row teaches this variable: `read -rs PW` stores the typed password in "
                                  "PW, the row shows how to use it and `unset PW`; a literal would leak the secret",
    ("shell-basics.md", 'rm -rf -- "${DIR:?}"/*'): "the Prefer row teaches the ${VAR:?} guard on a variable path; a "
                                                   "literal path would drop the lesson and make it a concrete rm -rf",
    ("kubernetes.md", 'argocd repo add harbor.example.com/charts --type helm --name harbor-charts --enable-oci '
                      '--username "$HARBOR_ROBOT" --password "$HARBOR_SECRET"'):
        "the row teaches reading the robot account's secret from shell variables (`read -rs HARBOR_SECRET`); a literal "
        "would put a password on a copyable line and in shell history",
    ("cloud-iac-cicd.md", 'sudo gitlab-runner register --non-interactive --url "https://gitlab.example.com" --token '
                          '"$RUNNER_TOKEN" --executor "docker" --docker-image "alpine:3.22" --name "ci-01-docker"'):
        "the runner token is a secret: a literal glrt- value would sit on a copyable line, in shell history and in "
        "screenshots; the --token row says to store it with `read -rs RUNNER_TOKEN`",
}

CARDS_DIR = ROOT / "commands"          # a test may point this at a scratch copy
HEADINGS_FIXTURE = ROOT / "tests" / "fixtures" / "decoder_card_headings.json"
INTRO = "INTRO.md"
WINDOWS_FILE = "windows-and-macos.md"
DOCKER_FILE = "docker-and-containers.md"
CLOUD_FILE = "cloud-iac-cicd.md"
NETWORK_FILE = "network.md"
PREFER_HEAD = "If you would reach for"
PART_HEAD = "Part"
KINDS = ("prefer-from", "prefer-to", "start", "read", "part", "fence")
MTR_TICKET = "mtr -rwbc 100 8.8.8.8"
# batch 11 adds the other clients that log in through the local socket as your OS user's role
PG_TOOLS = {"psql", "pg_dump", "pg_restore", "pg_basebackup", "pg_ctlcluster", "pgbackrest", "pg_dumpall", "createdb",
            "dropdb", "vacuumdb", "pgbench"}
# run as root on the node, where sudo is not installed by default: no sudo on their lines, "root on the node" in their
# cards' Safety line; none is a root head (Lists.test_lists), so the root rule never asks for sudo on them
PROXMOX_TOOLS = {"qm", "pct", "pvecm", "pveum", "proxmox-backup-manager", "pvesh", "pvesm", "vzdump",
                 "corosync-cfgtool"}
PROXMOX_NOTE = "root on the Proxmox node"
PROXMOX_SAFETY = "root on the node"
DOCKER_NOTE = "docker group"
# well-known environment variables, never playbook placeholders (a set, not VARIABLE_STANDS: one entry per use would be noise)
SHELL_VARS_OK = {"HOME", "USER", "PATH", "PWD", "SHELL", "EDITOR", "KUBECONFIG", "LASTEXITCODE"}
AWK_VARS = {"NF", "NR", "FNR"}        # `awk '{print $NF}'`: awk fields, not shell variables
VAR_RE = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)")
SEPARATOR_RE = re.compile(r"\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?")
SC_RE = re.compile(r"sc\s")
SAFE_DIRS = ("/tmp/", "/var/tmp/", "/home/", "/dev/null")
# one-part paths of a Mac (and Unix) in windows-and-macos.md: arguments, not Windows /switches (`du -sh /Users`)
MAC_TOP_DIRS = {"/Applications", "/Library", "/System", "/Users", "/Volumes", "/private", "/tmp", "/var", "/etc",
                "/usr", "/opt", "/bin", "/sbin", "/dev", "/cores", "/home"}
# read-only views that run complete without arguments and need root: after a Next-step arrow, `vgs` alone is a line
NO_ARG_ROOT = {"lvs", "pvs", "vgs", "pvdisplay", "vgdisplay", "lvdisplay", "blkid", "dmesg", "lastb", "aa-status",
               "fs_usage", "dmidecode", "hwclock", "aureport", "ipvsadm", "iptables-save",
               "smem", "slabtop", "iotop", "turbostat", "iftop", "nethogs", "losetup", "powermetrics", "spindump"}
VERSION_HELP = {"--version", "-V", "--help", "-?"}       # asking a tool for its version or help needs no root or role
V_NOT_VERSION = {"fsck", "lsof"}       # fsck -V is verbose (and reads fstab, checks disks), lsof -V lists misses

# --------------------------------------------------------------------------- the sudo table
# commands the audit found without sudo, by head: any use needs root (FU.root_only covers dmesg, lsof, iotop,
# ausearch, ss -p, strace -p, du on a system path, tcpdump capture, sshd -T/-t)
ROOT_HEADS: dict[str, str] = {
    **dict.fromkeys(("ufw", "nft", "firewall-cmd", "fail2ban-client", "cscli"), "firewall"),
    **dict.fromkeys(("usermod", "useradd", "userdel", "visudo", "aa-status", "setcap", "setsebool", "lastb",
                     "lynis"), "accounts"),
    **dict.fromkeys(("mdadm", "fdisk", "parted", "sgdisk", "growpart", "fsck", "e2fsck", "tune2fs", "losetup",
                     "lvextend", "pvs", "vgs", "lvs", "umount", "chattr", "smartctl"), "disk"),
    # they open a block device, write LVM metadata or the swap state, or (ceph) read the root-only admin keyring;
    # exportfs -ra rewrites the kernel's export table (and Debian/Ubuntu keep exportfs in /usr/sbin);
    # blkid without root prints only its cache (stale, or nothing for a new disk). Rules below: swapon (--show
    # needs no root, but Debian keeps it in /usr/sbin), mkfs* (ROOT_PREFIXES). User-dependent (by hand): fuser,
    # fallocate, mkswap, findmnt --verify, zfs, iotop-c, e4defrag.
    **dict.fromkeys(("resize2fs", "xfs_growfs", "xfs_repair", "xfs_db", "dumpe2fs", "wipefs", "blkid", "hdparm",
                     "nvme", "pvresize", "pvcreate", "vgcreate", "vgextend", "lvcreate", "lvreduce", "pvdisplay",
                     "vgdisplay", "lvdisplay", "swapoff", "ceph", "exportfs"), "disk"),
    # slabtop reads /proc/slabinfo (mode 0400); the *-bpfcc tools (ROOT_SUFFIXES) load eBPF programs. User-dependent
    # (by hand): kill, renice, taskset, ps, top, pidstat, lsns, pmap, gdb -p, ltrace -p, gcore, cpupower frequency-info.
    **dict.fromkeys(("smem", "turbostat", "perf", "py-spy", "slabtop", "bpftrace"), "process"),
    # rewrite /boot or the boot loader; grubby --default-kernel without root prints a wrong "/boot" (facts.md, Rocky 9)
    **dict.fromkeys(("update-grub", "grub-mkconfig", "grub2-mkconfig", "grub-install", "grubby"), "boot"),
    **dict.fromkeys(("unattended-upgrade",), "packages"),
    **dict.fromkeys(("modprobe", "reboot", "shutdown", "poweroff", "halt"), "services"),
    # rewrite the initramfs in /boot; read the firmware tables (/sys/firmware/dmi, mode 0400), the BMC (/dev/ipmi0)
    # or the RTC (/dev/rtc0). User-dependent (by hand): coredumpctl (your own crashes), loginctl, chronyc makestep,
    # rc-service (status may run unprivileged), needrestart (user mode lists your own processes), lsinitrd.
    **dict.fromkeys(("update-initramfs", "dracut", "dmidecode", "ipmitool", "hwclock"), "boot and hardware"),
    # k3s (batch 13): its data, kubeconfig (/etc/rancher/k3s/k3s.yaml) and bundled crictl socket are root's by
    # default; kubeadm: rules below (version and the config printers read nothing of the node); etcdctl and etcdutl:
    # rules below (root when they read the node's certificates or data files). By hand: `containerd config dump` is
    # written with sudo (config.toml's mode is not documented, sudo is harmless: facts-verify change 25), no rule
    **dict.fromkeys(("nsenter", "crictl", "ctr", "dockerd", "k3s"), "node tools"),
    **dict.fromkeys(("postmap", "filebeat", "mysqldump", "mysqlbinlog", "xtrabackup", "gitlab-runner"), "apps"),
    # postgresql-common's cluster tools (Debian, Ubuntu) write /etc/postgresql and the cluster's systemd unit; the
    # databases card runs them with sudo (pg_ctlcluster and pg_lsclusters: PG_TOOLS and by hand)
    **dict.fromkeys(("pg_createcluster", "pg_dropcluster", "pg_upgradecluster"), "PostgreSQL clusters"),
    # macOS (batch 15): powermetrics, spindump and wdutil refuse a normal user; periodic runs root's maintenance
    # scripts. Rules below: dscacheutil -flushcache, mdutil -i/-E (change indexing), tmutil listbackups/latestbackup
    # (Apple's man page: root and Full Disk Access), launchctl changes in the system domain. By hand: killall -HUP
    # mDNSResponder (root's process), tmutil thinlocalsnapshots/deletelocalsnapshots (written with sudo, VERIFY),
    # lsof on your own app.
    **dict.fromkeys(("fs_usage", "sysdiagnose", "powermetrics", "spindump", "wdutil", "periodic"), "macOS"),
    **dict.fromkeys(("arping", "iftop", "nethogs", "conntrack", "ipvsadm", "wg-quick"), "network"),
    # certbot's config, work and log dirs are root's; rndc reads the root-only control key; the rest rewrite /etc
    **dict.fromkeys(("certbot", "rndc", "update-ca-certificates", "update-ca-trust", "a2enmod", "a2dismod",
                     "a2ensite", "a2dissite", "a2enconf", "a2disconf"), "web and TLS"),
    # they write the account files, the kernel's audit and SELinux/AppArmor state, or read root-only logs and
    # caches; runuser refuses any caller but root. User-dependent (by hand): chage -l, passwd -S/USER, faillock,
    # gpasswd (a group admin may), restorecon and chcon (on your own files), loginctl terminate-*.
    **dict.fromkeys(("adduser", "groupadd", "runuser", "sss_cache"), "accounts"),
    **dict.fromkeys(("auditctl", "augenrules", "aureport", "setenforce", "semanage", "aa-complain", "aa-enforce",
                     "apparmor_parser"), "audit and MAC"),
    # text and shell tools (batch 9): no head is root-only; root depends on the path or owner, so by hand: grep, zcat,
    # zgrep, awk, ls, find, multitail on /var/log; tee, sed -i, install, mv, cp, ln, mktemp, tar -x into /etc or /root;
    # chown to another user; readlink and ls on another user's /proc/PID.
}
ROOT_PREFIXES = ("iptables", "ip6tables", "fsck.", "mkfs")  # iptables-save, ip6tables -S, fsck.ext4, mkfs.xfs
SWAPON_READ = {"--show", "-s", "--summary", "--noheadings", "--bytes", "--raw"}    # list the active areas only
ROOT_SUFFIXES = ("-bpfcc",)                             # BCC tools on Ubuntu/Debian: execsnoop-bpfcc, runqlat-bpfcc
APT_CHANGING = {"install", "remove", "purge", "upgrade", "full-upgrade", "dist-upgrade", "autoremove", "autopurge",
                "update", "reinstall", "clean", "autoclean", "build-dep", "satisfy", "edit-sources"}
APT_SIMULATE = {"-s", "--simulate", "--dry-run", "--just-print", "--no-act", "--recon"}
APT_MARK_CHANGING = {"hold", "unhold", "auto", "manual", "minimize-manual"}
DNF_CHANGING = {"install", "remove", "erase", "upgrade", "update", "downgrade", "reinstall", "autoremove",
                "distro-sync", "swap", "makecache", "clean", "config-manager", "mark", "upgrade-minimal",
                "groupinstall", "groupremove", "localinstall"}
DNF_CHANGING_PAIRS = {("history", "undo"), ("history", "redo"), ("history", "rollback"), ("group", "install"),
                      ("group", "remove"), ("group", "upgrade"), ("module", "enable"), ("module", "disable"),
                      ("module", "reset"), ("module", "install"), ("module", "remove"), ("module", "switch-to"),
                      ("versionlock", "add"), ("versionlock", "delete"), ("versionlock", "clear"),
                      ("versionlock", "exclude")}
# packages (batch 10): apk writes /etc/apk and /var/cache/apk (Alpine: doas); info, search, list, policy, version read.
# dpkg and rpm: the install/remove/configure modes write the package database; the query and verify modes read it.
# pro: attaching, enabling and fixing change the host (`pro fix --dry-run`, `status`, `security-status` read;
# facts-verify row 89: the dry run works as a normal user). dnf makecache/clean stay root: as a normal user dnf
# builds and cleans a private per-user cache (row 91), so the plain form runs but never repairs the system cache
# the card's "corrupt metadata" step is about (17c policy).
# postconf -e/-X/-# rewrite main.cf; update-alternatives --set/--config/... repoint links in /etc/alternatives.
APK_CHANGING = {"add", "del", "upgrade", "update", "fix", "cache"}
DPKG_CHANGING = {"-i", "--install", "-r", "--remove", "-P", "--purge", "--configure", "--unpack", "--triggers-only",
                 "--set-selections", "--clear-selections", "--update-avail", "--merge-avail", "--clear-avail",
                 "-A", "--record-avail", "--add-architecture", "--remove-architecture"}
RPM_CHANGING_LONG = {"--install", "--upgrade", "--freshen", "--reinstall", "--erase", "--import", "--rebuilddb",
                     "--initdb", "--setperms", "--setugids", "--restore"}
RPM_CHANGING_LETTERS = set("iUFe")          # -ivh, -Uvh, -e; in a query (-qi) or verify (-Va) bundle they do not
RPM_READ_LETTERS = set("qVK")
PRO_CHANGING = {"fix", "attach", "detach", "enable", "disable", "refresh", "auto-attach"}
POSTCONF_CHANGING = {"-e", "-X", "-#"}
ALTERNATIVES_CHANGING = {"--set", "--config", "--auto", "--install", "--remove", "--remove-all", "--all",
                         "--set-selections"}
SNAP_CHANGING = {"install", "remove", "refresh", "revert", "enable", "disable", "set", "unset", "connect",
                 "disconnect", "alias", "unalias", "prefer", "switch", "start", "stop", "restart", "forget", "ack"}
SYSTEMCTL_CHANGING = {"start", "stop", "restart", "reload", "try-restart", "reload-or-restart",
                      "try-reload-or-restart", "enable", "disable", "reenable", "preset", "preset-all", "mask",
                      "unmask", "link", "revert", "edit", "set-property", "daemon-reload", "daemon-reexec", "kill",
                      "clean", "freeze", "thaw", "isolate", "reset-failed", "set-default", "set-environment",
                      "unset-environment", "import-environment", "reboot", "poweroff", "halt", "kexec", "rescue",
                      "emergency", "default", "add-wants", "add-requires"}
MOUNT_VALUE_FLAGS = {"-t", "--types", "-o", "--options", "-O", "--test-opts", "-L", "--label", "-U", "--uuid"}
IP_NETNS_CHANGING = {"exec", "add", "del", "delete", "attach", "set"}     # `ip netns` alone (the list) needs no root
NETPLAN_CHANGING = {"try", "apply", "generate"}               # generate writes the backends' files under /run
WG_NO_ROOT = {"genkey", "genpsk", "pubkey"}                              # key helpers; `wg`, `wg show` need root
MDUTIL_CHANGING = {"-i", "-E"}
TMUTIL_ROOT = {"listbackups", "latestbackup"}                          # Apple's tmutil(8) marks these two
LAUNCHCTL_CHANGING = {"bootstrap", "bootout", "kickstart", "enable", "disable", "kill", "load", "unload", "remove"}
# kubeadm (batch 13): init, join, reset, upgrade, certs, token, phase, kubeconfig write or read /etc/kubernetes; these
# print the binary's version, built-in defaults or a fresh random value, or convert a file you name
KUBEADM_NO_ROOT = {("version",), ("completion",), ("help",), ("config", "images", "list"), ("config", "print"),
                   ("config", "migrate"), ("config", "validate"), ("token", "generate"), ("certs", "certificate-key")}


def _subcommand(args: list[str], value_flags=frozenset()) -> list[str]:
    """The non-option words of a command's arguments, in order (an option in value_flags takes the next word)."""
    out, i = [], 0
    while i < len(args):
        w = args[i]
        if w.startswith("-"):
            i += 2 if (w in value_flags and "=" not in w) else 1
            continue
        out.append(w)
        i += 1
    return out


def _system_path(args: list[str]) -> bool:
    return any(w.startswith("/") and not w.startswith(SAFE_DIRS) for w in args)


def decoder_root(words: list[str]):
    """What makes a command root-only by the Decoder's table (ROOT_HEADS and the rules by subcommand), or None."""
    head, args = cd.normalize_head(words[0]), words[1:]
    if head in ROOT_HEADS:
        return f"{head} ({ROOT_HEADS[head]})"
    if head.startswith(ROOT_PREFIXES):
        return head
    if head.endswith(ROOT_SUFFIXES):
        return f"{head} (loads eBPF programs)"
    subs = _subcommand(args)
    first = subs[0] if subs else ""
    if head in ("apt", "apt-get"):
        return f"{head} {first}" if first in APT_CHANGING and not set(args) & APT_SIMULATE else None
    if head == "apt-mark":
        return f"apt-mark {first}" if first in APT_MARK_CHANGING else None
    if head in ("dnf", "yum"):
        if first in DNF_CHANGING or tuple(subs[:2]) in DNF_CHANGING_PAIRS:
            return f"{head} {' '.join(subs[:2])}"
        return None
    if head == "apk":
        return f"apk {first}" if first in APK_CHANGING else None
    if head == "dpkg":
        hit = next((w for w in args if w in DPKG_CHANGING or w.startswith("--configure=")), None)
        return f"dpkg {hit}" if hit else None
    if head == "rpm":
        letters = set().union(*(set(w[1:]) for w in args if re.fullmatch(r"-[A-Za-z]+", w)))
        if any(w.split("=", 1)[0] in RPM_CHANGING_LONG for w in args):
            return "rpm (changes the package database)"
        return "rpm -i/-U/-e (changes packages)" if letters & RPM_CHANGING_LETTERS and not letters & RPM_READ_LETTERS \
            else None
    if head == "pro":
        return f"pro {first}" if first in PRO_CHANGING and "--dry-run" not in args else None
    if head == "postconf":
        return "postconf -e (rewrites main.cf)" if any(w in POSTCONF_CHANGING for w in args) else None
    if head == "update-alternatives":
        hit = next((w for w in args if w in ALTERNATIVES_CHANGING), None)
        return f"update-alternatives {hit}" if hit else None
    if head == "snap":
        return f"snap {first}" if first in SNAP_CHANGING and "--list" not in args else None
    if head == "journalctl":
        user = any(w in ("--user", "--user-unit") or w.startswith("--user-unit=") for w in args)
        return None if user else "journalctl reads the system journal (Ruling 11)"
    if head == "systemctl":
        subs = _subcommand(args, cd.TOOL_VALUE_FLAGS_BY_TOOL["systemctl"])
        if "--user" in args or not subs or subs[0] not in SYSTEMCTL_CHANGING:
            return None
        return f"systemctl {subs[0]}"
    if head == "sysctl":
        change = any(w in ("-w", "--write", "-p", "--load", "--system") or w.startswith("--load=") or
                     ("=" in w and not w.startswith("-")) for w in args)
        return "sysctl (sets a value)" if change else None
    if head == "crontab":
        return "crontab -u (another user's table)" if "-u" in args else None
    if head == "mount":
        if "-a" in args or "--all" in args or _subcommand(args, MOUNT_VALUE_FLAGS):
            return "mount (mounts a file system)"
        return None
    if head == "truncate":
        return "truncate on a system path" if _system_path(args) else None
    if head == "restic":
        return "restic on a system path" if _system_path(args) else None
    if head == "softwareupdate":    # -i, -ia, --install; not --install-rosetta (Apple's article runs it without sudo)
        install = any(w == "--install" or (w.startswith("-") and not w.startswith("--") and "i" in w[1:])
                      for w in args)
        return "softwareupdate -i (installs)" if install else None
    if head == "log":
        return "log collect" if first == "collect" else None
    if head == "cloud-init":                 # clean removes /var/lib/cloud (and --logs, --machine-id); status reads
        return "cloud-init clean (removes its state)" if first == "clean" else None
    if head == "mdutil":                     # -i on/off and -E change indexing; -s (status) reads
        return "mdutil -i/-E (changes indexing)" if any(w in MDUTIL_CHANGING for w in args) else None
    if head == "dscacheutil":
        return "dscacheutil -flushcache" if "-flushcache" in args else None
    if head == "tmutil":
        return f"tmutil {first} (root and Full Disk Access)" if first in TMUTIL_ROOT else None
    if head == "launchctl":
        domain = subs[1] if len(subs) > 1 else ""
        if first in LAUNCHCTL_CHANGING and (domain == "system" or domain.startswith("system/")):
            return f"launchctl {first} in the system domain"
        return None
    if head == "ip":
        ip_flags = cd.TOOL_VALUE_FLAGS_BY_TOOL["ip"]
        for w in args:                                 # ip's own options come before the object
            if not w.startswith("-"):
                break
            if w in ("-n", "-netns") or w.startswith("-netns="):
                return "ip -n NS (enters a named namespace)"
        subs = _subcommand(args, ip_flags)
        return f"ip netns {subs[1]}" if subs[:1] == ["netns"] and subs[1:2] and subs[1] in IP_NETNS_CHANGING else None
    if head == "netplan":
        return f"netplan {first}" if first in NETPLAN_CHANGING else None
    if head == "wg":
        return None if first in WG_NO_ROOT else "wg (reads the interface's keys and peers)"
    if head == "systemd-run":                      # Ruling 14: a system unit needs root; --user runs your own
        return None if "--user" in args else "systemd-run (starts a system unit)"
    if head == "swapon":                           # bare `swapon` and --show list; anything else enables swap
        return None if all(w in SWAPON_READ or w.startswith("--show=") for w in args) else "swapon (enables swap)"
    if head == "kubeadm":
        subs = _subcommand(args, {"-o", "--output", "--config", "--kubeconfig"})
        if any(tuple(subs[:len(k)]) == k for k in KUBEADM_NO_ROOT):
            return None
        return f"kubeadm {' '.join(subs[:2])} (node tools: /etc/kubernetes)"
    if head in ("etcdctl", "etcdutl"):        # the node's etcd certificates and data directory are root's
        values = [w.split("=", 1)[1] if w.startswith("--") and "=" in w else w for w in args]
        return f"{head} on the node's certificates or data" if _system_path(values) else None
    if head == "gdb":                          # attaching, like strace -p: Yama and other users' processes (facts.md)
        attach = any(w in ("-p", "-pid", "--pid") or w.startswith(("--pid=", "-pid=")) for w in args)
        return "gdb -p (attach)" if attach else None
    if head == "traceroute":
        tcp = any(w == "--tcp" or (re.fullmatch(r"-[A-Za-z]+", w) and "T" in w) for w in args)
        return "traceroute -T (TCP SYN probes)" if tcp else None
    return None


def needs_root(words: list[str]):
    """What makes a command root-only (FU.root_only, then the Decoder's table), or None. Asking only for the
    version or the help (`iptables -V`) needs no root."""
    if _version_or_help(words):
        return None
    return FU.root_only(words) or decoder_root(words)


def _version_or_help(words: list[str]) -> bool:
    flags = VERSION_HELP - {"-V"} if cd.normalize_head(words[0]) in V_NOT_VERSION else VERSION_HELP
    return bool(words[1:]) and all(w in flags for w in words[1:])


# What changes state, for the "look first" rule (final review, 22 Dec 2026: the ufw allow card started by opening a
# port, the nft card led with a live DNAT rule). tool -> its changing subcommands; the package tools, systemctl,
# sysctl, mount and swapon use decoder_root, whose rules for them are the changing forms. `netplan generate` is left
# out: it renders files under /run and does not touch the running network.
STATE_SUBCOMMANDS = {
    "ufw": {"allow", "deny", "reject", "limit", "insert", "prepend", "delete", "route", "enable", "disable", "reset",
            "reload", "default", "logging"},
    "nft": {"add", "insert", "delete", "replace", "flush", "create", "destroy"},
    "netplan": {"try", "apply"},
    "resolvectl": {"dns", "domain", "default-route", "revert", "flush-caches", "log-level"},
    "rndc": {"flush", "flushname", "flushtree", "reload", "reconfig", "retransfer", "freeze", "thaw", "stop", "halt"},
    "kubectl": {"apply", "create", "delete", "run", "debug", "expose", "set", "scale", "autoscale", "patch", "edit",
                "replace", "label", "annotate", "taint", "drain", "cordon", "uncordon"},
    "docker": {"run", "create", "rm", "rmi", "start", "stop", "restart", "kill", "update", "build", "pull", "push",
               "login", "logout"},
    "helm": {"install", "upgrade", "uninstall", "rollback"},
    "terraform": {"init", "apply", "destroy", "import", "force-unlock"},
    "git": {"reset", "revert", "commit", "push", "pull", "merge", "rebase", "clean", "filter-repo"},
    "restic": {"init", "backup", "forget", "prune", "unlock", "restore"},
}
STATE_BY_ROOT_RULE = {"apt", "apt-get", "apt-mark", "dnf", "yum", "apk", "dpkg", "rpm", "snap", "pro", "postconf",
                      "update-alternatives", "systemctl", "sysctl", "mount", "swapon", "systemd-run"}
# any run of these changes something (iptables, certbot, gzip, tar, dd and pgbench: by option, below)
STATE_HEADS = {"umount", "modprobe", "swapoff", "mkswap", "a2enmod", "a2dismod", "a2ensite", "a2dissite", "a2enconf",
               "a2disconf", "update-ca-certificates", "update-ca-trust", "useradd", "adduser", "usermod", "groupadd",
               "setenforce", "setsebool", "setcap", "setfacl", "chmod", "chown", "chgrp", "rm", "mv", "cp", "ln",
               "mkdir", "touch", "truncate", "fallocate", "kill", "killall", "pkill", "renice", "reboot", "shutdown",
               "poweroff", "halt", "growpart", "ssh-copy-id", "scp", "rsync", "tee", "mktemp", "script", "logger",
               "pg_basebackup", "sudoedit", "vim", "nano", "export"}
DRY_LONG = ("--dry-run", "--simulate", "--check")
DRY_N = {"ssh-copy-id", "rsync"}                                      # their dry run is an n among the letters


def changes_state(words: list[str]):
    """What a command changes (a short name), or None when it only reads, rehearses (--dry-run) or is not known."""
    head, args = cd.normalize_head(words[0]), words[1:]
    if _version_or_help(words) or any(w.startswith(DRY_LONG) for w in args):
        return None
    letters, _ = FU._letters(args, set())
    subs = _subcommand(args, cd.TOOL_VALUE_FLAGS_BY_TOOL.get(head, frozenset()))
    if head in STATE_SUBCOMMANDS:
        if head == "nft":
            return "nft -f" if "f" in letters and "c" not in letters else \
                next((f"nft {w}" for w in subs[:1] if w in STATE_SUBCOMMANDS[head]), None)
        return next((f"{head} {w}" for w in subs[:1] if w in STATE_SUBCOMMANDS[head]), None)
    if head in STATE_BY_ROOT_RULE:
        return decoder_root(words)
    if head.startswith(("iptables", "ip6tables")):
        return f"{head} (edits the rules)" if letters & set("ADIFPRXNZ") else None
    if head == "certbot":
        return None if subs[:1] in (["certificates"], ["plugins"]) else "certbot (issues, renews or deletes)"
    if head == "gzip":
        return None if letters & set("ltcd") else "gzip FILE (writes or replaces it)"
    if head == "tar":
        return "tar (writes files)" if letters & set("cxru") or re.match(r"[cxru]", args[0] if args else "") else None
    if head == "dd":
        return "dd of=" if any(w.startswith("of=") and w != "of=/dev/null" for w in args) else None
    if head == "pgbench":
        return "pgbench -i" if "i" in letters else None
    if head in DRY_N and "n" in letters:
        return None
    return f"{head}" if head in STATE_HEADS else None


# --------------------------------------------------------------------------- reading the files
def card_text(name: str) -> str:
    return (CARDS_DIR / name).read_text(encoding="utf-8-sig")


def family_names() -> list[str]:
    """Every family file under CARDS_DIR (README.md and INTRO.md are not families)."""
    return sorted(p.name for p in CARDS_DIR.glob("*.md") if p.name not in cd.NOT_FAMILIES)


def card_name(heading: str) -> str:
    """The card name of a '### ' line, as command_decoder.parse_family reads it."""
    return heading[4:].partition(" — ")[0].strip().strip("`").strip()


def card_keys() -> set:
    """First words of every card's Match keys, over every family file."""
    out = set()
    for name in family_names():
        for c in cd.parse_family(str(CARDS_DIR / name))["cards"]:
            out.update(k.split()[0] for k in c["keys"])
    return out


def cells(row: str) -> list[str]:
    """The cells of a Markdown table row. A | inside a code span, or escaped as \\|, does not split (the page's
    table extension reads backticks the same way: INTRO.md's `| grep -v 127.0.0.1` is one cell)."""
    s = row.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") and not s.endswith("\\|") else s
    out, cur, i, tick = [], [], 0, 0
    while i < len(s):
        ch = s[i]
        if ch == "`":
            j = i
            while j < len(s) and s[j] == "`":
                j += 1
            run = j - i
            if tick == 0 and re.search(r"(?<!`)" + "`" * run + r"(?!`)", s[j:]):
                tick = run
            elif tick == run:
                tick = 0
            cur.append(s[i:j])
            i = j
            continue
        if ch == "\\" and s[i + 1:i + 2] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "|" and not tick:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    out.append("".join(cur).strip())
    return out


def spans(cell: str) -> list[str]:
    return [m.group(2).strip() for m in cd.CODE_SPAN_RE.finditer(cell)]


def _cards(lines_out):
    """(line number, card name) of every '### ' line outside fences."""
    return [(n, card_name(line)) for n, line, outside, _ in lines_out if outside and line.startswith("### ")]


def tables(name: str, text: str = None):
    """(line number, card name or "", header's first cell, cells) for every data row of every table outside fences."""
    text = card_text(name) if text is None else text
    walk = list(C._walk(text))
    heads = _cards(walk)
    out, head = [], None
    for n, line, outside, _ in walk:
        if not (outside and line.lstrip().startswith("|")):
            head = None
            continue
        row = cells(line)
        if head is None:
            head = row[0]
            continue
        if SEPARATOR_RE.fullmatch(line.strip()):
            continue
        card = next((c for s, c in reversed(heads) if s <= n), "")
        out.append((n, card, head, row))
    return out


def _places(name: str, text: str = None):
    """places() plus, for fence lines, whether the prompt is a root one."""
    text = card_text(name) if text is None else text
    lines = text.split("\n")
    walk = list(C._walk(text))
    heads = _cards(walk)
    keys = card_keys()
    bounds = [s for s, _ in heads] + [len(lines) + 1]
    read_words = {}
    for (start, card), end in zip(heads, bounds[1:]):
        hits = cd.labelled("\n".join(lines[start:end - 1]), cd.READ_PART)
        read_words.setdefault(card, _read_run(hits[0][1]) if hits else [])
    out = []
    for n, card, head, row in tables(name, text):
        if head == PREFER_HEAD and len(row) >= 2:
            out += [(n, "prefer-from", card, s, False) for s in spans(row[0])]
            out += [(n, "prefer-to", card, s, False) for s in spans(row[1])]
        elif head == PART_HEAD:
            for s in spans(row[0]):
                words = cd.command_words(s)
                if words and cd.normalize_head(words[0]) in keys and not _inside(s.split(), read_words.get(card)):
                    out.append((n, "part", card, s, False))
    for (start, card), end in zip(heads, bounds[1:]):
        body = "\n".join(lines[start:end - 1])         # the lines after the heading, up to the next one
        for label, kind in ((cd.START_PART, "start"), (cd.READ_PART, "read")):
            out += [(start + 1 + i, kind, card, cmd, False) for i, cmd, _ in cd.labelled(body, label) if cmd]
    for block in C._blocks(1, text):
        card = next((c for s, c in reversed(heads) if s <= block.open), "")
        out += [(n, "fence", card, line, root) for n, line, root in FU.block_lines(block)]
    return sorted(out, key=lambda p: (p[0], KINDS.index(p[1])))


def _read_run(read: str) -> list[str]:
    """The Read command's words with the wrappers of each stage stripped (sudo, sudo -u USER, watch) and the heads
    kept, stages joined by "|": `sudo modprobe br_netfilter` and `modprobe br_netfilter` both give ["modprobe",
    "br_netfilter"], so a Part row `modprobe br_netfilter` or `reboot shutdown` (under `last -x reboot shutdown`) is
    a run of the Read line, checked with it, for every Read line alike (before: the first word was dropped, which
    was the head of a plain Read line but only `sudo` of a sudo one)."""
    out = []
    for seg in (s for s in cd._shell_words(read) if s):
        out += (["|"] if out else []) + cd.command_words(seg)
    return out


def _inside(words: list[str], seq) -> bool:
    """True when words is a contiguous run of seq (the Read command's words, _read_run): a Part row such as
    `reboot shutdown` under `last -x reboot shutdown` explains part of the Read line, not a command of its own."""
    k = len(words)
    return bool(seq) and any(seq[i:i + k] == words for i in range(len(seq) - k + 1))


def places(name: str, text: str = None) -> list[tuple[int, str, str, str]]:
    """(line number, kind, card name or "", command) for every place the rules read in a file under commands/."""
    return [p[:4] for p in _places(name, text)]


def parsed(name: str, text: str = None) -> list[dict]:
    """The cards of a family file as the build reads them (command_decoder.parse_family), from the file or a text."""
    if text is None:
        return cd.parse_family(str(CARDS_DIR / name))["cards"]
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / name
        path.write_text(text, encoding="utf-8")
        return cd.parse_family(str(path))["cards"]


def card_bodies(name: str, text: str = None) -> dict:
    """card name -> body_md, as the build reads it."""
    return {c["name"]: c["body_md"] for c in parsed(name, text)}


def card_section(text: str, card: str) -> str:
    """The text of one card: its '### ' line up to the next one."""
    lines, walk = text.split("\n"), list(C._walk(text))
    heads = _cards(walk)
    bounds = [s for s, _ in heads] + [len(lines) + 1]
    for (start, c), end in zip(heads, bounds[1:]):
        if c == card:
            return "\n".join(lines[start - 1:end - 1])
    return ""


def intro(text: str) -> str:
    """A family file's text before its first card."""
    walk = list(C._walk(text))
    first = next((n for n, line, outside, _ in walk if outside and line.startswith("### ")), None)
    lines = text.split("\n")
    return "\n".join(lines[:first - 1] if first else lines)


def card_headings(text: str) -> list[str]:
    """Every '### ' line and every 'Match:' line outside fences, in order."""
    return [line.rstrip() for _, line, outside, _ in C._walk(text)
            if outside and (line.startswith("### ") or line.startswith("Match:"))]


# --------------------------------------------------------------------------- weight
def _flatten_ps(line: str) -> str:
    """PowerShell: a hashtable @{...}, a script block {...} or a subexpression (...) becomes one word "_"."""
    out, depth = [], 0
    for ch in line:
        if ch in "{(":
            if depth == 0:
                if out and out[-1] == "@":
                    out.pop()
                out.append("_")
            depth += 1
        elif ch in "})" and depth:
            depth -= 1
        elif depth == 0:
            out.append(ch)
    return "".join(out)


def _is_option(word: str, windows: bool) -> bool:
    if windows:
        if re.match(r"--?[A-Za-z]", word):
            return True
        return (bool(re.match(r"/[A-Za-z]", word)) and "/" not in word[1:]   # /all, /kb:5031234; not /var/log
                and word.rstrip("/") not in MAC_TOP_DIRS)                       # nor a one-part macOS path: /Users
    return word.startswith("-") and word not in ("-", "--")


def weight(command: str, name: str = "") -> int:
    """How flag-heavy a command is: option words (a bundle such as -tlnp counts once; long options once each), plus
    pipeline and list stages beyond the first, plus quoted arguments that hold a space, plus 1 and the weight of
    each $(...) inside; a quoted script run by a wrapper (watch 'ss -tnp') weighs what its command weighs. Wrappers
    (sudo -u USER, watch, ...) are stripped first (command_decoder.command_words). In windows-and-macos.md a word
    starting with - or / followed by a letter is an option (a /path with a second / is not), and @{...}, {...} and
    (...) are one word."""
    windows = name == WINDOWS_FILE
    line = _flatten_ps(command) if windows else command
    inner = []

    def grab(m):
        inner.append(m.group(1) if m.group(1) is not None else m.group(2))
        return "_"

    flat = cd.SUBST_RE.sub(grab, line)
    segs = [s for s in cd._shell_words(flat) if s]
    w = max(len(segs) - 1, 0)
    for raw in segs:
        words = cd.command_words(raw)
        if words and " " in words[0]:                 # a quoted script: watch 'ss -tnp', sh -c "..."
            w += weight(words[0], name)
            words = words[:1]
        for word in words[1:]:
            if _is_option(word, windows) or " " in word:
                w += 1
    return w + sum(1 + weight(sub, name) for sub in inner)


def has_pipe(command: str) -> bool:
    try:
        lex = shlex.shlex(command, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        lex.commenters = ""
        return any(t in ("|", "|&") for t in lex)
    except ValueError:
        return bool(re.search(r"(?<!\|)\|(?!\|)", command))


# --------------------------------------------------------------------------- who a command runs as
def _run_user(prefix: list[str]):
    """'root', the -u USER of sudo/doas, or None when the wrapper words hold no sudo/doas."""
    user = None
    for i, w in enumerate(prefix):
        if w in ("sudo", "doas"):
            user = "root"
        elif user and w in ("-u", "--user") and i + 1 < len(prefix):
            user = prefix[i + 1]
        elif user and w.startswith("--user="):
            user = w.split("=", 1)[1]
        elif user and w.startswith("-u") and len(w) > 2:
            user = w[2:]
    if user is None:
        return None
    return "root" if user in FU.ROOT_USERS else user


def _basename_head(words: list[str]) -> list[str]:
    """An absolute-path head read as its name: `/usr/sbin/fdisk -l` is fdisk (Ruling 9 writes /usr/sbin forms)."""
    head = words[0] if words else ""
    if head.startswith("/") and "/" in head[1:] and " " not in head:
        return [head.rsplit("/", 1)[1], *words[1:]]
    return words


def _commands(line: str, ctx, wrap, _depth: int = 0):
    """(command words, ctx) for every command in a line: each segment of a pipeline or list, quoted scripts (watch
    'ss -tnp', sh -c '...'), commands run by nsenter or ip netns exec, and $(...) substitutions (these run with the
    line's own ctx). wrap(wrapper words, ctx) gives the ctx a wrapper prefix (sudo -u postgres, doas) leaves. A
    command inside a container (docker/kubectl exec) is not followed. FU.runs's walk, with absolute-path heads read
    as their names (FU.runs stops at them)."""
    if _depth > 4:
        return
    inner = []

    def grab(m):
        inner.append(m.group(1) if m.group(1) is not None else m.group(2))
        return " _ "

    for raw in cd._shell_words(cd.SUBST_RE.sub(grab, line)):
        words = cd.command_words(raw)
        c = wrap(raw[:len(raw) - len(words)], ctx)
        while words:
            words = _basename_head(words)
            if " " in words[0]:
                yield from _commands(" ".join(words), c, wrap, _depth + 1)
                break
            if not cd.WORD_RE.match(words[0]):
                break
            yield words, c
            if cd.normalize_head(words[0]) in FU.CONTAINER_TOOLS:
                break
            nested = cd._nested(words)
            following = cd.command_words(nested)
            c = wrap(nested[:len(nested) - len(following)], c)
            words = following
    for sub in inner:
        yield from _commands(sub, ctx, wrap, _depth + 1)


def runs(line: str, root: bool = False):
    """(command words, runs as root) for every command in a line, as FU.runs (absolute-path heads read as names)."""
    return _commands(line, root, lambda prefix, r: r or FU._sudo_root(prefix))


def users(line: str, user=None):
    """(command words, the user a sudo/doas runs it as, or None) for every command in a line: runs(), but keeping
    the -u USER of sudo (the postgres and Proxmox rules need it)."""
    return _commands(line, user, lambda prefix, u: _run_user(prefix) or u)


def doas_runs(line: str):
    """(command words, run under doas) for every command in a line (Ruling 10: Alpine lines say doas)."""
    return _commands(line, False, lambda prefix, d: d or "doas" in prefix)


def _names_host(args: list[str]) -> bool:
    return any(w in ("-h", "--host") or w.startswith(("--host=", "postgres://", "postgresql://")) or
               (w.startswith("-h") and len(w) > 2 and not w.startswith("--")) or "host=" in w for w in args)


# --------------------------------------------------------------------------- findings (before the lists)
LABEL_RE = re.compile(r"^\*\*[^*]+\*\*")         # "**Compared with `ping`:**", "**Next step:**": a label, not a line


def _runnable(span: str, after: str = "") -> bool:
    """A span is a line to run when any of its commands (each stage after |, &&, ||, ;, and the script of
    `sudo sh -c '…'`) is a command word with at least one argument (`dmesg -T`, `sudo ss -ltnp`, `ss && dmesg -T`),
    when it is a pipeline or list (`dmesg | tail`), or when it is a one-word read-only view that runs complete
    without arguments after a Next-step arrow (→ `vgs`, → `sample` or `spindump`: NO_ARG_ROOT, _after_arrow). Not a bare name elsewhere (`dmesg`,
    `ss`: the Decoder names tools that way) or a flag (`-p`). Quotes keep their | and ; (`grep -E 'a|b' f`)."""
    cmds = list(runs(span))
    if not cmds:
        return False
    if len([s for s in cd._shell_words(span) if s]) > 1 or any(len(w) >= 2 for w, _ in cmds):
        return True
    return len(cmds) == 1 and cd.normalize_head(cmds[0][0][0]) in NO_ARG_ROOT and _after_arrow(after)


ARROW_TAIL_RE = re.compile(r"(?:(`+)[^`]*\1|,|\bor|\band|\bthen)\s*$")


def _after_arrow(before: str) -> bool:
    """True when the text before a span ends in the Next-step arrow, with only code spans and `,` / or / and / then
    between: "→ `sample` or `spindump`", "→ `growpart`, then `vgs`"."""
    rest = before.rstrip()
    while True:
        m = ARROW_TAIL_RE.search(rest)
        if not m or m.start() == m.end():
            return rest.endswith("→")
        rest = rest[:m.start()].rstrip()


def prose_places(name: str, text: str = None) -> list[tuple[int, str, str]]:
    """(line number, card name or "", command) for every runnable code span in prose: outside fences, headings,
    Match/Instead of lines, the Start/Read label lines and a line's leading bold label; in tables, the cells the
    other places do not read (Prefer: from the Because column on; Part: the Meaning column; other tables: all)."""
    text = card_text(name) if text is None else text
    walk = list(C._walk(text))
    heads = _cards(walk)
    out = []
    for n, line, outside, _ in walk:
        st = line.lstrip()
        if (not outside or st.startswith(("|", "#", "```", "~~~")) or line.startswith(("Match:", "Instead of:"))
                or line.startswith((cd.START_PART, cd.READ_PART))):
            continue
        card = next((c for s, c in reversed(heads) if s <= n), "")
        body = LABEL_RE.sub("", st)
        out += [(n, card, m.group(2).strip(), body[:m.start()]) for m in cd.CODE_SPAN_RE.finditer(body)]
    for n, card, head, row in tables(name, text):
        skip = 2 if head == PREFER_HEAD else 1 if head == PART_HEAD else 0
        out += [(n, card, m.group(2).strip(), cell[:m.start()]) for cell in row[skip:]
                for m in cd.CODE_SPAN_RE.finditer(cell)]
    return sorted(((n, card, s) for n, card, s, before in out if _runnable(s, before)), key=lambda p: p[0])


def root_findings(name: str, text: str = None) -> list[tuple[int, str, str, str, str]]:
    """(line, kind, card, command, what) for every place but prefer-from, and every runnable span in prose
    (kind "prose"), with a root-only command that neither its own sudo/doas nor a root prompt covers, before
    ALLOWED_SUDO."""
    out = []
    prose = [(n, "prose", card, cmd, False) for n, card, cmd in prose_places(name, text)]
    for n, kind, card, cmd, root in sorted(_places(name, text) + prose, key=lambda p: p[0]):
        if kind == "prefer-from":
            continue
        for words, as_root in runs(cmd, root):
            why = needs_root(words)
            if why and not as_root:
                out.append((n, kind, card, cmd, f"{why} needs root: start it with sudo"))
                break
    return out


def pg_findings(name: str, text: str = None) -> list[tuple[int, str, str, str, str]]:
    """The same for a PostgreSQL tool that runs neither under sudo -u postgres nor against a named host (-h)."""
    out = []
    prose = [(n, "prose", card, cmd, False) for n, card, cmd in prose_places(name, text)]
    for n, kind, card, cmd, _ in sorted(_places(name, text) + prose, key=lambda p: p[0]):
        if kind == "prefer-from":
            continue
        for words, user in users(cmd):
            if (cd.normalize_head(words[0]) in PG_TOOLS and user != "postgres" and not _names_host(words[1:])
                    and not _version_or_help(words)):
                out.append((n, kind, card, cmd, f"{words[0]} runs as the postgres user: sudo -u postgres"))
                break
    return out


def sudo_findings(name: str, text: str = None) -> list[tuple[int, str, str, str, str]]:
    """Both rules, in line order: what ALLOWED_SUDO may excuse."""
    return sorted(root_findings(name, text) + pg_findings(name, text), key=lambda f: f[0])


def prefer_rows(name: str, text: str = None):
    """(line, first cell, prefer-from command, first prefer-to command) for every Prefer row with both."""
    out = []
    for n, _, head, row in tables(name, text):
        if head == PREFER_HEAD and len(row) >= 2:
            frm, to = spans(row[0]), spans(row[1])
            if frm and to:
                out.append((n, row[0], frm[0], to[0]))
    return out


def row_findings(name: str, text: str = None) -> list[tuple[int, str, str, str]]:
    """Prefer rows that trade a plain command (weight 0) for a flag-heavy one (weight >= 2), before ROW_STANDS."""
    return [r for r in prefer_rows(name, text) if weight(r[2], name) == 0 and weight(r[3], name) >= 2]


def variable_findings(name: str, text: str = None, stands=None) -> list[tuple[int, str, str, str, list]]:
    """(line, kind, card, command, [placeholder names]) for Start/Read/Prefer-to commands with a playbook variable,
    minus the places in VARIABLE_STANDS (or `stands`)."""
    stands = VARIABLE_STANDS if stands is None else stands
    out = []
    for n, kind, card, cmd in places(name, text):
        if kind not in ("start", "read", "prefer-to") or (name, cmd) in stands:
            continue
        bad = [v for v in VAR_RE.findall(cmd) if re.search(r"[A-Z]", v) and not re.search(r"[a-z]", v)
               and v not in SHELL_VARS_OK | AWK_VARS]
        if bad:
            out.append((n, kind, card, cmd, bad))
    return out


def stand_problems(stands, guarded_cards, text: str = None) -> list[str]:
    """What is wrong with a VARIABLE_STANDS-style dict: empty reason, unguarded file, stale entry."""
    errs = []
    for (name, cmd), reason in stands.items():
        if not reason.strip():
            errs.append(f"{name}: {cmd}: a VARIABLE_STANDS entry needs its reason")
        if name not in guarded_cards:
            errs.append(f"{name}: {cmd}: VARIABLE_STANDS names a file the rules do not check")
        elif cmd not in {f[3] for f in variable_findings(name, text, stands={})}:
            errs.append(f"{name}: {cmd}: stale: the variable rule no longer reports this command (remove the entry)")
    return errs


def missing_starts(name: str, text: str = None) -> list[tuple[int, str, str]]:
    """(line, card, Read command) for cards whose Read command weighs 2 or more and that have no Start-with pair."""
    ps = places(name, text)
    has_start = {card for _, kind, card, _ in ps if kind == "start"}
    return [(n, card, cmd) for n, kind, card, cmd in ps
            if kind == "read" and card not in has_start and weight(cmd, name) >= 2]


def look_first_findings(name: str, text: str = None) -> list[tuple[int, str, str, str]]:
    """(line, card, Start or Read command, what) for the "look first" rule (plan, constraint 4: a changing form sits
    below the read-only form): a Start that itself changes state; and a card with no Start whose Safety line begins
    with "changes state" or whose Read line changes state. Before LOOK_FIRST_STANDS."""
    ps = places(name, text)
    safety = {c["name"]: c["safety"] for c in parsed(name, text)} if name != INTRO else {}
    has_start = {card for _, kind, card, _ in ps if kind == "start"}
    out = []
    for n, kind, card, cmd in ps:
        what = next((w for w in (changes_state(words) for words, _ in runs(cmd)) if w), None)
        if kind == "start" and what:
            out.append((n, card, cmd, f"the Start line changes state ({what}): start with a read-only look"))
        elif kind == "read" and card not in has_start and (what or safety.get(card, "").startswith("changes state")):
            out.append((n, card, cmd, "the card changes state and has no Start: start with a read-only look"))
    return out


def start_findings(name: str, text: str = None, check_first=None) -> list[tuple[int, str, str, str]]:
    """(line, card, Start command, what) for each Start-with pair that breaks the format (command_decoder's
    start_problems), has no Read line, or is heavier than its Read line or carries a pipe the Read has not, minus
    the pairs in CHECK_FIRST (or `check_first`)."""
    check_first = CHECK_FIRST if check_first is None else check_first
    ps, bodies, reads, out = places(name, text), card_bodies(name, text), {}, []
    for _, kind, card, cmd in ps:
        if kind == "read":
            reads.setdefault(card, cmd)
    for n, kind, card, cmd in ps:
        if kind != "start":
            continue
        out += [(n, card, cmd, p) for p in cd.start_problems(bodies.get(card, ""))]
        read = reads.get(card)
        if read is None:
            out.append((n, card, cmd, "a Start-with pair needs a Read line below it"))
        elif (name, card, cmd) in check_first:
            continue
        elif weight(cmd, name) > weight(read, name):
            out.append((n, card, cmd, "the Start command is heavier than the Read one (CHECK_FIRST takes a "
                                      "read-only check or dry run of a changing Read line)"))
        elif has_pipe(cmd) and not has_pipe(read):
            out.append((n, card, cmd, "a pipe in Start, none in Read"))
    return out


def note_findings(name: str, text: str = None) -> list[tuple[int, str]]:
    """(line, what) for the owner's decision 2: no sudo on docker lines (in any family) and one "docker group" note in the docker
    family's intro; the Proxmox note in the cloud family's intro; no sudo on a Proxmox tool's line or prose span, and
    "root on the node" in the Safety line of every card that matches a Proxmox tool. Docker prose is not read: the
    intro's note names `sudo docker ps` as the alternative to the group, and the docker login Trap names `sudo
    docker` to say that a registry login is per user; both are mentions, and no copyable docker span in prose has
    sudo (17d)."""
    text = card_text(name) if text is None else text
    out = []
    if name == DOCKER_FILE and intro(text).count(DOCKER_NOTE) != 1:
        out.append((1, "the family intro says once that docker needs the docker group or sudo"))
    if name == CLOUD_FILE and PROXMOX_NOTE not in intro(text):
        out.append((1, "the family intro needs the note 'run these as root on the Proxmox node'"))
    spans_ = [(n, cmd, False) for n, _, _, cmd in places(name, text)]
    spans_ += [(n, cmd, True) for n, _, cmd in prose_places(name, text)]
    for n, cmd, prose in sorted(spans_):
        for words, user in users(cmd):
            head = cd.normalize_head(words[0])
            if head == "docker" and user and not prose:
                out.append((n, f"no sudo on docker lines (the docker family's intro has the note): {cmd}"))
            elif head in PROXMOX_TOOLS and user:
                out.append((n, f"Proxmox tools run as root on the node, without sudo: {cmd}"))
    lines = text.split("\n")
    for card in parsed(name, text):
        if {k.split()[0] for k in card["keys"]} & PROXMOX_TOOLS and PROXMOX_SAFETY not in card["safety"]:
            n = next(i for i, line in enumerate(lines, 1)
                     if line.startswith("### ") and card_name(line) == card["name"])
            out.append((n, f"{card['name']}: the Safety line says 'run as {PROXMOX_SAFETY}' (owner decision 2)"))
    return sorted(out)


def _mtr_z(words: list[str]) -> bool:
    """An mtr report form with -z among its option letters (-rwbzc, -r -z, --aslookup)."""
    letters, longs = FU._letters(words[1:], FU.MTR_VALUE_LETTERS)
    return FU.mtr_kind(words) == "report" and ("z" in letters or "--aslookup" in longs)


def mtr_findings(name: str, text: str = None) -> list[tuple[int, str]]:
    """(line, what) for owner decision 3: the ticket form is `mtr -rwbc 100 HOST` and -z an extra with its own row,
    so no place or prose span runs an mtr report with -z, and no Prefer row points at an mtr report form."""
    text = card_text(name) if text is None else text
    out = []
    spans_ = [(n, kind, cmd) for n, kind, _, cmd in places(name, text) if kind != "prefer-from"]
    spans_ += [(n, "prose", cmd) for n, _, cmd in prose_places(name, text)]
    for n, kind, cmd in sorted(spans_):
        runs_ = [w for w, _ in runs(cmd)]
        if any(_mtr_z(w) for w in runs_):
            out.append((n, f"the ticket form is `{MTR_TICKET}`; -z is an extra with its own row: {cmd}"))
        elif kind == "prefer-to" and any(FU.mtr_kind(w) == "report" for w in runs_):
            out.append((n, f"a Prefer row points at an mtr report form; point at plain mtr: {cmd}"))
    return out


def sc_findings(name: str, text: str = None) -> list[tuple[int, str]]:
    """(line, span or line) for `sc` written where PowerShell 5.1 reads it as Set-Content: a code span outside
    fences, or a command line of a fence that is not cmd.exe's."""
    text = card_text(name) if text is None else text
    out = []
    for n, line, outside, _ in C._walk(text):
        if outside:
            out += [(n, m.group(2).strip()) for m in cd.CODE_SPAN_RE.finditer(line) if SC_RE.match(m.group(2).strip())]
    for block in C._blocks(1, text):
        if block.lang not in ("cmd", "bat"):                # in cmd.exe, sc is sc.exe
            out += [(n, line) for n, line, _ in FU.block_lines(block) if any(w[0] == "sc" for w, _ in runs(line))]
    return sorted(out)


START_NEAR_RE = re.compile(r"^\s*(?:[-*>]\s+)?[*_]*\s*Starts?\s+with\s*[*_]*\s*[:*`]", re.I)


def label_findings(name: str, text: str = None) -> list[tuple[int, str]]:
    """(line, line text) for a near-miss Start-with label on any card (indented, in a list or quote, no colon, not
    bold, "Starts with", any case), followed soon by `:`, `*` or a backtick (prose "Start with the …" is not one):
    the build does not read it as a pair, so it renders as a stray sentence and the rules do not see its command."""
    text = card_text(name) if text is None else text
    return [(n, line.strip()) for n, line, outside, _ in C._walk(text)
            if outside and START_NEAR_RE.match(line) and not line.startswith(cd.START_PART)]


def output_sudo_findings(name: str, text: str = None) -> list[tuple[int, str]]:
    """(line, line text) for sudo inside sample output: in a fence that is not a command language, a line that
    starts with `sudo ` but has no prompt. A command shown above its output keeps its `$ ` prompt; output itself
    never gets sudo (plan: 'sudo only where root is needed; never inside sample output'). No allow-list on purpose
    (17a review, decided in 17d): no sample output in the cards starts a line with `sudo `; should a real output do so
    one day (a `ps -o args` column, a sudoers dump), add a dict keyed (file, card, line) with a reason, like
    ALLOWED_SUDO, rather than a prompt that would make the output look like a command."""
    text = card_text(name) if text is None else text
    out = []
    for block in C._blocks(1, text):
        if block.lang in cd.CMD_LANGS:
            continue
        out += [(block.open + 1 + k, raw.strip()) for k, raw in enumerate(block.body)
                if re.match(r"\s*sudo\s", raw) and not cd.PROMPT_RE.match(raw)]
    return out


def apk_findings(name: str, text: str = None) -> list[tuple[int, str, str]]:
    """(line, kind, command) for an apk command that changes packages without doas (Ruling 10: Alpine has no sudo by
    default, so its lines say `doas apk add PKG`); a root prompt (`alpine:~# apk add …`) needs nothing."""
    out = []
    prose = [(n, "prose", card, cmd, False) for n, card, cmd in prose_places(name, text)]
    for n, kind, _, cmd, root in sorted(_places(name, text) + prose, key=lambda p: p[0]):
        if kind == "prefer-from" or root:
            continue
        if any(cd.normalize_head(w[0]) == "apk" and decoder_root(w) and not d for w, d in doas_runs(cmd)):
            out.append((n, kind, cmd))
    return out


# --------------------------------------------------------------------------- the tests
def guarded():
    return list(GUARDED_CARDS)


class Rules(unittest.TestCase):
    def test_start_with_where_the_read_line_has_flags(self):
        for name in guarded():
            for n, card, cmd in missing_starts(name):
                if (name, card) in READ_STANDS:
                    continue
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {card}: the Read command is flag-heavy (weight {weight(cmd, name)}): "
                              f"add a **Start with:** pair with the plain form above it: {cmd}")

    def test_start_is_the_plainer_form(self):
        for name in guarded():
            for n, card, cmd, what in start_findings(name):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {card}: {what}: {cmd}")

    def test_look_before_a_change(self):
        for name in guarded():
            for n, card, cmd, what in look_first_findings(name):
                if (name, card, cmd) in LOOK_FIRST_STANDS:
                    continue
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {card}: {what}: {cmd}")

    def test_start_label_spelt_right(self):
        for name in guarded():
            for n, line in label_findings(name):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: a near-miss label: write `{cd.START_PART} `cmd`` at the start of the "
                              f"line: {line}")

    def test_root_commands_have_sudo(self):
        for name in guarded():
            for n, kind, card, cmd, why in root_findings(name):
                if (name, card, cmd) in ALLOWED_SUDO:
                    continue
                with self.subTest(file=name, line=n, kind=kind):
                    self.fail(f"{name}:{n} ({kind}, {card or 'intro'}): {why}: {cmd}")

    def test_postgres_tools_run_as_postgres(self):
        for name in guarded():
            for n, kind, card, cmd, why in pg_findings(name):
                if (name, card, cmd) not in ALLOWED_SUDO:
                    with self.subTest(file=name, line=n):
                        self.fail(f"{name}:{n} ({kind}, {card}): {why}: {cmd}")

    def test_alpine_package_lines_use_doas(self):
        for name in guarded():
            for n, kind, cmd in apk_findings(name):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n} ({kind}): Alpine lines say doas (Ruling 10): "
                              f"doas {cmd.removeprefix('sudo ')}")

    def test_no_sudo_in_sample_output(self):
        for name in guarded():
            for n, line in output_sudo_findings(name):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: sudo inside sample output: give a shown command its `$ ` prompt, and "
                              f"leave output as the tool prints it: {line}")

    def test_docker_and_proxmox_notes(self):
        for name in guarded():
            for n, what in note_findings(name):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {what}")

    def test_mtr(self):
        for name in guarded():
            text = card_text(name)
            for n, line in enumerate(text.split("\n"), 1):
                if "-rwbzc" in line:
                    with self.subTest(file=name, line=n):
                        self.fail(f"{name}:{n}: the ticket form is `{MTR_TICKET}`; -z is an extra with its own row")
            for n, what in mtr_findings(name, text):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {what}")
        if NETWORK_FILE in guarded():
            text = card_text(NETWORK_FILE)
            mine = [(kind, cmd) for _, kind, card, cmd in places(NETWORK_FILE, text) if card == "mtr"]
            starts = [cmd for kind, cmd in mine if kind == "start"]
            reads = [cmd for kind, cmd in mine if kind == "read"]
            self.assertEqual(len(starts), 1, "the mtr card has one **Start with:** pair")
            self.assertEqual([FU.mtr_kind(w) for w, _ in runs(starts[0])][:1], ["plain"],
                             f"the mtr card starts with the live view, `mtr HOST`: {starts[0]}")
            self.assertEqual([" ".join(r.split()) for r in reads], [MTR_TICKET])
            parts = [row[0] for _, card, head, row in tables(NETWORK_FILE, text) if card == "mtr" and head == PART_HEAD]
            self.assertIn("`-z`", parts, "the mtr card keeps a table row for -z (which network owns a hop)")

    def test_prefer_rows_do_not_trade_plain_for_flag_heavy(self):
        for name in guarded():
            for n, first, frm, to in row_findings(name):
                if (name, first) in ROW_STANDS:
                    continue
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: a Prefer row replaces the plain `{frm}` with the flag-heavy `{to}` "
                              f"(weight {weight(to, name)}): lead with a plain form")

    def test_no_playbook_variables(self):
        for name in guarded():
            for n, kind, card, cmd, bad in variable_findings(name):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n} ({kind}, {card or 'intro'}): write a literal example instead of "
                              f"{', '.join('$' + v for v in bad)}: {cmd}")

    def test_windows_service_tool(self):
        if WINDOWS_FILE in guarded():
            for n, cmd in sc_findings(WINDOWS_FILE):
                with self.subTest(line=n):
                    self.fail(f"{WINDOWS_FILE}:{n}: write sc.exe (in PowerShell 5.1 `sc` is Set-Content): {cmd}")

    def test_alpine_lines(self):
        for (name, card), finding in ALPINE_CARDS.items():
            if name in guarded():
                with self.subTest(file=name, card=card):
                    self.assertRegex(card_section(card_text(name), card), ALPINE_LINE_RE,
                                     f"{name}: {card}: add one 'Alpine: ...' line ({finding})")

    def test_card_headings_and_keys_unchanged(self):
        want = json.loads(HEADINGS_FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(sorted(want), family_names(), "the family files changed")
        for name in family_names():
            with self.subTest(file=name):
                self.assertEqual(card_headings(card_text(name)), want[name])


class Lists(unittest.TestCase):
    def test_lists(self):
        real = set(family_names()) | {INTRO}
        self.assertEqual(len(GUARDED_CARDS), len(set(GUARDED_CARDS)), "GUARDED_CARDS lists a file twice")
        for name in GUARDED_CARDS:
            with self.subTest(guarded=name):
                self.assertIn(name, real, "GUARDED_CARDS takes family files under commands/ and INTRO.md")
        for (name, card), reason in READ_STANDS.items():
            with self.subTest(read_stands=(name, card)):
                self.assertTrue(reason.strip(), "a READ_STANDS entry needs its reason")
                self.assertIn(name, GUARDED_CARDS, "READ_STANDS names a file the rules do not check")
                self.assertIn(card, card_bodies(name), "no such card")
                self.assertIn(card, {c for _, c, _ in missing_starts(name)},
                              "stale: the card has a Start-with pair or a light Read line (remove the entry)")
        for (name, first), reason in ROW_STANDS.items():
            with self.subTest(row_stands=(name, first)):
                self.assertTrue(reason.strip(), "a ROW_STANDS entry needs its reason")
                self.assertIn(name, GUARDED_CARDS, "ROW_STANDS names a file the rules do not check")
                self.assertIn(first, {r[1] for r in row_findings(name)},
                              "stale: no flagged Prefer row has this first cell (remove the entry)")
        for (name, card, cmd), reason in ALLOWED_SUDO.items():
            with self.subTest(allowed_sudo=(name, card, cmd)):
                self.assertTrue(reason.strip(), "an ALLOWED_SUDO entry needs its reason")
                self.assertIn(name, GUARDED_CARDS, "ALLOWED_SUDO names a file the rules do not check")
                self.assertIn((card, cmd), {(f[2], f[3]) for f in sudo_findings(name)},
                              "stale: the sudo rule no longer flags this command on this card (remove the entry)")
        for (name, card, cmd), reason in LOOK_FIRST_STANDS.items():
            with self.subTest(look_first_stands=(name, card, cmd)):
                self.assertTrue(reason.strip(), "a LOOK_FIRST_STANDS entry needs its reason")
                self.assertIn(name, GUARDED_CARDS, "LOOK_FIRST_STANDS names a file the rules do not check")
                self.assertIn((card, cmd), {(f[1], f[2]) for f in look_first_findings(name)},
                              "stale: the look-first rule no longer reports this command (remove the entry)")
        for (name, card, cmd), reason in CHECK_FIRST.items():
            with self.subTest(check_first=(name, card, cmd)):
                self.assertTrue(reason.strip(), "a CHECK_FIRST entry needs its reason")
                self.assertIn(name, GUARDED_CARDS, "CHECK_FIRST names a file the rules do not check")
                self.assertIn((name, card, cmd), {(name, f[1], f[2]) for f in start_findings(name, check_first={})},
                              "stale: no such Start, or it is no heavier than its Read line (remove the entry)")
                safety = next((c["safety"] for c in parsed(name) if c["name"] == card), "")
                self.assertIn("changes state", safety, "CHECK_FIRST is for a card whose Read line changes state")
        self.assertEqual(PROXMOX_TOOLS & set(ROOT_HEADS), set(),
                         "Proxmox tools run as root on the node: not root heads")
        for tool in sorted(PROXMOX_TOOLS):
            with self.subTest(proxmox=tool):
                self.assertIsNone(needs_root([tool, "status"]), "the root rule must not ask for sudo on a Proxmox tool")
        for err in stand_problems(VARIABLE_STANDS, GUARDED_CARDS):
            with self.subTest(variable_stands=err):
                self.fail(err)
        for (name, card), finding in ALPINE_CARDS.items():
            with self.subTest(alpine_cards=(name, card)):
                self.assertTrue(finding.strip(), "an ALPINE_CARDS entry names its audit finding")
                self.assertIn(name, real, "no such file")
                self.assertIn(card, card_bodies(name), "no such card")


# --------------------------------------------------------------------------- fixed examples
MTR_CARD_TODAY = """# Network

| If you would reach for | Prefer | Because |
|---|---|---|
| `ping 8.8.8.8` | `mtr -rwbzc 100 8.8.8.8` | ping gives one end-to-end loss figure |
| `netstat -tulpn` | `ss -ltnp 'sport = :443'` | same socket table |

### mtr — where along the path packets are lost
Match: mtr
Instead of: ping, traceroute
Safety: read-only · sends probe packets to every hop on the path

**In one line:** `mtr` is traceroute and ping combined.

**Read the command:** `mtr -rwbzc 100 8.8.8.8`

| Part | Meaning |
|---|---|
| `-r` | report mode |
| `-z` | show the AS number of each hop |
| `-T -P 443` | probe with TCP SYN to port 443 |

**What the output tells you:**

```
HOST: web01                        Loss%   Snt   Last   Avg  Best  Wrst StDev
  1.|-- 10.0.1.1                    0.0%   100    0.4   0.5   0.3   1.1   0.1
```

**Next step:** loss from an ISP hop onward → send the `-rwbzc 100` report to the ISP.
"""

PAIR_CARD = """# Sockets

### ss — which ports listen
Match: ss
Safety: read-only

**In one line:** `ss` lists sockets.

**Start with:** `sudo ss -tulpn`
Look for your port in the Local Address column.

**Read the command:** `sudo ss -tlnp 'sport = :443' | grep -v 127.0.0.1`

| Part | Meaning |
|---|---|
| `-t` | TCP |
| `ss -s` | a summary of every socket type |
| `ufw status` | firewall view |
| `-tlnp` | flags |
| `grep -v 127.0.0.1` | an argument of the Read line's pipe, not a command of its own |

  **Start with:** `ss`
**Start with** `ss -s`

```bash
ss -s
root@web01:~# dmesg -T | tail
```

```
$ dmesg | tail -3
[ 1.0] booted
```
"""

PROSE_CARD = """# T

### t — x
Match: t
Instead of: ss -ltnp
Safety: read-only · `dnf install x` needs root

**In one line:** `t`.

**Compared with `ss -ltnp`:** it shows less; `sudo ss -ltnp` shows the owners.

**Read the command:** `ss -ltnp`

| Part | Meaning |
|---|---|
| `-p` | the process; like `dmesg -T`, it needs root |

**Next step:** `dnf install x`, then `sudo dnf install y`; a bare `dmesg` mention; `-p` alone.
"""


FIREWALL_CARD = """# F

### ufw allow — x
Match: ufw allow
Safety: changes state: edits the live firewall

**In one line:** `ufw`.

**Start with:** `sudo ufw allow 443/tcp`
It opens a port.

**Read the command:** `sudo ufw insert 1 deny from 198.51.100.23`

### nft — x
Match: nft
Safety: changes state: edits the live ruleset

**In one line:** `nft`.

**Read the command:** `sudo nft add rule ip nat prerouting dnat to 10.0.1.10`

### netplan — x
Match: netplan
Safety: `get` is read-only · changes state: `try`

**In one line:** `netplan`.

**Read the command:** `sudo netplan try`

**Next step:** `vacuumdb --all --analyze-in-stages`; `sudo -u postgres vacuumdb --all`.
"""


class Reader(unittest.TestCase):
    def test_look_first_rule(self):
        """The two cards the final review found, and the netplan card without its Start."""
        self.assertEqual([(card, "Start line" in what) for _, card, _, what in look_first_findings("x.md", FIREWALL_CARD)],
                         [("ufw allow", True), ("nft", False), ("netplan", False)])
        fixed = FIREWALL_CARD.replace("sudo ufw allow 443/tcp", "sudo ufw status numbered")
        self.assertEqual([card for _, card, *_ in look_first_findings("x.md", fixed)], ["nft", "netplan"])
        for cmd in ("ufw disable", "kubectl delete ns shop", "kubectl -n shop delete pod web", "nft -f /etc/nftables.conf",
                    "iptables -I DOCKER-USER -j DROP", "systemctl restart nginx", "apt update", "apt install nginx",
                    "umount /data", "resolvectl flush-caches", "certbot renew", "docker run --rm hello-world",
                    "dd if=/dev/zero of=/data/f", "terraform init", "rsync -av a/ b/"):
            with self.subTest(changes=cmd):
                self.assertTrue(any(changes_state(w) for w, _ in runs(cmd)))
        for cmd in ("ufw status numbered", "ufw show added", "kubectl get ns", "nft list tables", "nft -c -f /etc/nftables.conf",
                    "iptables -L DOCKER-USER -n -v", "iptables -S", "systemctl status nginx", "apt-get -s install nginx",
                    "netplan generate", "resolvectl status", "certbot certificates", "certbot renew --dry-run",
                    "docker ps", "kubectl create deployment web --image=nginx --dry-run=client -o yaml",
                    "growpart --dry-run /dev/nvme0n1 1", "ssh-copy-id -n -i k.pub u@h", "rsync -avn a/ b/", "tar -tzf a.tgz"):
            with self.subTest(reads=cmd):
                self.assertFalse(any(changes_state(w) for w, _ in runs(cmd)))

    def test_postgres_rule_reads_prose(self):
        self.assertEqual([(kind, cmd) for _, kind, _, cmd, _ in pg_findings("x.md", FIREWALL_CARD)],
                         [("prose", "vacuumdb --all --analyze-in-stages")])

    def test_docker_rule_reads_every_family(self):
        card = PAIR_CARD.replace("sudo ss -tulpn", "sudo docker ps")
        self.assertEqual([what.split(":")[0] for _, what in note_findings("kubernetes.md", card)],
                         ["no sudo on docker lines (the docker family's intro has the note)"])

    def test_alpine_line_pattern(self):
        for ok in ("Alpine: `ps` has no -p.", "On Alpine (BusyBox) it prints less.", "`doas apk add curl`"):
            self.assertRegex(ok, ALPINE_LINE_RE)
        self.assertNotRegex("Debian and Alpine install MariaDB's.", ALPINE_LINE_RE)

    def test_places_of_the_mtr_card_as_it_is_today(self):
        self.assertEqual(places(NETWORK_FILE, MTR_CARD_TODAY), [
            (5, "prefer-from", "", "ping 8.8.8.8"), (5, "prefer-to", "", "mtr -rwbzc 100 8.8.8.8"),
            (6, "prefer-from", "", "netstat -tulpn"), (6, "prefer-to", "", "ss -ltnp 'sport = :443'"),
            (15, "read", "mtr", "mtr -rwbzc 100 8.8.8.8")])
        self.assertEqual(missing_starts(NETWORK_FILE, MTR_CARD_TODAY), [])     # -rwbzc is one bundle: weight 1
        self.assertEqual([FU.mtr_kind(w) for w, _ in runs("mtr -rwbzc 100 8.8.8.8")], ["report"])
        self.assertEqual(row_findings(NETWORK_FILE, MTR_CARD_TODAY), [])
        self.assertEqual(sudo_findings(NETWORK_FILE, MTR_CARD_TODAY),     # network.md:9 in the audit (F3)
                         [(6, "prefer-to", "", "ss -ltnp 'sport = :443'",
                           "ss -p (process column) needs root: start it with sudo")])
        parts = [row[0] for _, card, head, row in tables(NETWORK_FILE, MTR_CARD_TODAY) if head == PART_HEAD]
        self.assertEqual(parts, ["`-r`", "`-z`", "`-T -P 443`"])

    def test_places_read_the_pair_through_labelled(self):
        got = places("x.md", PAIR_CARD)
        self.assertEqual(got, [
            (9, "start", "ss", "sudo ss -tulpn"),
            (12, "read", "ss", "sudo ss -tlnp 'sport = :443' | grep -v 127.0.0.1"),
            (17, "part", "ss", "ss -s"), (18, "part", "ss", "ufw status"),
            (26, "fence", "ss", "ss -s"), (27, "fence", "ss", "dmesg -T | tail"),
            (31, "fence", "ss", "dmesg | tail -3")])
        # the indented label (line 22) and the one without a colon (line 23) are no pair; `-tlnp` and
        # `grep -v 127.0.0.1` (part of the Read command) are no part places
        self.assertEqual([n for n, kind, _, _ in got if kind == "start"], [9])
        # root prompt on line 27 covers dmesg; the "$ dmesg" sample prompt on line 31 does not; ufw in the Part table
        self.assertEqual([(n, kind) for n, kind, *_ in root_findings("x.md", PAIR_CARD)],
                         [(18, "part"), (31, "fence")])

    def test_variable_rule(self):
        def card(read):
            return f"# T\n\n### t — x\nMatch: t\nSafety: read-only\n\n**In one line:** `t`.\n\n**Read the command:** `{read}`\n"
        # RED: a playbook placeholder in a Read line
        found = variable_findings("x.md", card("ssh $B uptime"))
        self.assertEqual([(f[1], f[3], f[4]) for f in found], [("read", "ssh $B uptime", ["B"])])
        self.assertEqual(variable_findings("x.md", card("ssh ${HOST:?} uptime"))[0][4], ["HOST"])
        # GREEN: environment variables that are never placeholders
        for ok in ("$SHELL", "$KUBECONFIG", "echo $LASTEXITCODE", "echo ${HOME}/x", "$EDITOR f"):
            self.assertEqual(variable_findings("x.md", card(ok)), [], ok)
        self.assertEqual(variable_findings("x.md", card("awk '{print $NF}' f")), [])
        # VARIABLE_STANDS silences exactly its place
        self.assertEqual(variable_findings("x.md", card("ssh $B uptime"), stands={("x.md", "ssh $B uptime"): "why"}), [])
        self.assertEqual(len(variable_findings("x.md", card("ssh $B uptime"), stands={("x.md", "other"): "why"})), 1)
        self.assertEqual(len(variable_findings("y.md", card("ssh $B uptime"), stands={("x.md", "ssh $B uptime"): "why"})), 1)

    def test_variable_stands_list_checks(self):
        errs = stand_problems({("x.md", "ssh $B uptime"): " "}, ["x.md"], "# T\n")
        self.assertTrue(any("reason" in e for e in errs))
        stale = stand_problems({("x.md", "ssh $B uptime"): "why"}, ["x.md"], "# T\n")
        self.assertTrue(any("stale" in e for e in stale))
        unguarded = stand_problems({("x.md", "c"): "why"}, [], "# T\n")
        self.assertTrue(any("do not check" in e for e in unguarded))

    def test_weight(self):
        for cmd, want in (("sudo ss -tlnp 'sport = :443'", 2), ("df -h", 1), ("kubectl get pods -A -o wide", 2),
                          ("mtr 8.8.8.8", 0), ("mtr -rwbc 100 8.8.8.8", 1), ("ping -c 4 8.8.8.8", 1),
                          ("sudo -u postgres pg_dump appdb", 0), ("journalctl -u app -b -p warning", 3),
                          ("sudo du -xh -d 1 / | sort -rh | head", 5), ("watch 'ss -s'", 1),
                          ("ps -p \"$(pgrep -f nginx)\"", 3), ("curl -sv -o /dev/null https://site", 2)):
            with self.subTest(cmd=cmd):
                self.assertEqual(weight(cmd), want)
        for cmd, want in (("Get-WinEvent -FilterHashtable @{...} -MaxEvents 30", 2),
                          ("Get-WinEvent -FilterHashtable @{LogName='System'; Level=1,2,3; "
                           "StartTime=(Get-Date).AddHours(-24)} -MaxEvents 40", 2),
                          ("Get-Process | Where-Object { $_.CPU -gt 100 }", 1), ("ipconfig /all", 1),
                          ("wusa /uninstall /kb:5031234 /quiet /norestart", 4), ("ls /var/log", 0),
                          ("log show --last 1h", 1), ("sc.exe qc Spooler", 0)):
            with self.subTest(cmd=cmd):
                self.assertEqual(weight(cmd, WINDOWS_FILE), want)

    def test_sudo_table(self):
        flagged = ("ufw status", "iptables-save", "ip6tables -S", "fsck.ext4 -f /dev/sdb1", "apt-get update",
                   "apt install nginx", "apt-mark hold kubelet", "dnf install nginx", "dnf history undo 42",
                   "snap install aws-cli --classic", "journalctl -u app -b", "systemctl restart nginx",
                   "systemctl mask --now app", "sysctl -w net.ipv4.ip_forward=1", "crontab -l -u www-data",
                   "mount -a", "mount /dev/sdb1 /mnt/data", "umount /data", "truncate -s 0 /var/log/app.log",
                   "restic backup /var/lib/docker/volumes", "softwareupdate -i -a", "log collect --output x",
                   "modprobe br_netfilter", "dmesg -T", "ss -tlnp", "nsenter -t 1 -n ss -ltn",
                   "kubeadm certs check-expiration", "arping -c 2 -I ens18 192.0.2.1", "netplan try",
                   "netplan apply", "ip netns exec client ping -c 2 10.10.2.20", "ip netns add red",
                   "ip -n client route", "iftop -i eno1", "nethogs eno1", "conntrack -L", "ipvsadm -Ln",
                   "wg show wg0", "wg", "wg-quick up wg0", "traceroute -T -p 443 192.0.2.10",
                   "ufw status verbose", "ufw insert 1 deny from 198.51.100.23", "iptables -L -n -v",
                   "iptables-legacy -S 2>/dev/null | wc -l", "iptables-nft -S", "iptables-save -t nat",
                   "nft list ruleset", "firewall-cmd --list-all", "firewall-cmd --state",
                   "fail2ban-client status sshd", "cscli decisions list", "certbot certificates",
                   "certbot renew --dry-run", "rndc reload", "update-ca-certificates", "update-ca-trust",
                   "a2ensite 000-catchall", "a2dismod mpm_prefork && a2enmod mpm_event",
                   "useradd --system --shell /usr/sbin/nologin demo", "adduser --disabled-password deploy",
                   "usermod -aG docker deploy", "groupadd -f sshusers", "visudo -cf /etc/sudoers.d/deploy",
                   "runuser -u postgres -- whoami", "sss_cache -E", "lastb", "aa-status",
                   "aa-complain /etc/apparmor.d/usr.sbin.nginx", "aa-enforce PROFILE",
                   "apparmor_parser -r /etc/apparmor.d/usr.sbin.mysqld", "setcap cap_net_raw+ep /usr/local/bin/x",
                   "setsebool -P httpd_can_network_connect on", "setenforce 0", "semanage port -l",
                   "auditctl -l", "augenrules --load", "aureport -au", "ausearch -k sudoers", "lynis audit system",
                   "sshd -t", "smem -k", "slabtop -o -s c", "turbostat --quiet", "perf top -p 1234",
                   "py-spy dump --pid 1234", "execsnoop-bpfcc -T", "offcputime-bpfcc -p 1234 10", "bpftrace -l",
                   "lsof -i :443", "strace -p 1234", "timeout 10 strace -c -f -p 1234", "update-grub",
                   "grubby --default-kernel", "grub-install /dev/sdb", "grub2-mkconfig -o /boot/grub2/grub.cfg",
                   "systemd-run --unit=backup /usr/local/bin/backup.sh", "systemd-run -p CPUQuota=50% yes",
                   "fdisk -l", "parted -l", "sgdisk -G /dev/sdb", "mdadm --detail /dev/md0", "fsck -n /dev/xvdb1",
                   "e2fsck -f /dev/sdb1", "tune2fs -l /dev/sda1", "dumpe2fs -h /dev/sda1", "resize2fs /dev/sda1",
                   "xfs_growfs /", "xfs_repair -n /dev/sdb1", "xfs_db -r -c frag /dev/sdb1", "growpart /dev/sda 1",
                   "pvs", "vgs", "lvs", "pvdisplay", "pvresize /dev/sda3", "pvcreate /dev/sdc",
                   "vgcreate vgdata /dev/sdc", "vgextend vgdata /dev/sdc", "lvcreate -s -L 5G -n snap vg/lv",
                   "lvextend -r -l +100%FREE vg/lv", "lvreduce -L 10G vg/lv", "losetup -l", "mkfs.ext4 /dev/sdb1",
                   "mkfs -t ext4 /dev/sdb1", "mkfs.xfs -f /dev/sdb1", "wipefs -n /dev/sdb", "blkid /dev/sdb1",
                   "hdparm -tT /dev/sda", "smartctl -a /dev/sda", "nvme list", "swapon /swapfile", "swapon -a",
                   "swapoff -a", "umount /data", "chattr -i /srv/site/index.html", "ceph status", "ceph osd df",
                   "iotop -o", "du -sh /var/log", "exportfs -v", "exportfs -ra",
                   # services, logs and boot (batch 8)
                   "journalctl -u docker -e", "journalctl -k -b -1", "journalctl --disk-usage", "journalctl -t myapp",
                   "systemctl daemon-reload", "systemctl set-default multi-user.target", "systemctl reset-failed",
                   "systemctl disable --now cockpit.socket", "systemctl revert UNIT", "systemctl poweroff",
                   "reboot", "poweroff", "halt", "shutdown -r +5", "shutdown /r /o /t 0", "update-initramfs -u",
                   "dracut -f", "dmidecode -t memory", "ipmitool sel list", "hwclock --show",
                   "sysctl --system",
                   # packages and apps (batch 10)
                   "apk add curl", "apk del curl", "apk update", "apk upgrade", "dpkg -i ./pkg.deb",
                   "dpkg --configure -a", "dpkg -P apache2", "rpm -ivh pkg.rpm", "rpm -Uvh pkg.rpm", "rpm -e nginx",
                   "rpm --import RPM-GPG-KEY", "rpm --rebuilddb", "pro fix CVE-2024-6387", "pro enable livepatch",
                   "postconf -e 'relayhost = [smtp.example.com]:587'", "postmap /etc/postfix/sasl_passwd",
                   "update-alternatives --set iptables /usr/sbin/iptables-nft", "update-alternatives --config java",
                   "dnf versionlock add nginx", "dnf config-manager setopt fedora.enabled=0", "dnf clean all",
                   "dnf makecache", "dnf reinstall nginx", "yum install nginx", "apt-get install -y nginx",
                   "apt purge nginx", "apt autoremove", "apt full-upgrade", "apt-mark unhold kubelet",
                   "snap revert aws-cli", "unattended-upgrade --dry-run --debug",
                   # databases and backups (batch 11): heads from Task 2, and restic on a system path
                   "filebeat test output", "mysqldump --single-transaction appdb", "xtrabackup --backup --target-dir=/srv/x",
                   "mysqlbinlog /var/lib/mysql/binlog.000003", "restic restore latest --target /srv/restore-test",
                   # docker and containers (batch 12): node tools on the runtime's root-only socket; dockerd
                   "crictl ps -a", "crictl logs --tail 20 ID", "ctr namespaces ls", "ctr -n k8s.io containers ls",
                   "dockerd --validate", "dockerd --debug", "nsenter -t 1234 -n ss -tlnp",
                   "docker inspect -f '{{.State.Pid}}' c1 | xargs -I{} nsenter -t {} -n ss -tln",
                   # kubernetes (batch 13): node tools; etcd's certificates and data files are root's
                   "kubeadm upgrade plan", "kubeadm upgrade apply v1.34.1", "kubeadm token list", "kubeadm reset -f",
                   "kubeadm init --pod-network-cidr=10.244.0.0/16", "kubeadm init phase certs apiserver",
                   "k3s etcd-snapshot ls", "k3s kubectl get nodes", "k3s crictl pull docker.io/library/alpine:3.20",
                   "k3s server --cluster-reset", "etcdctl --cacert=/etc/kubernetes/pki/etcd/ca.crt endpoint health",
                   "etcdctl --key /etc/kubernetes/pki/etcd/server.key endpoint status",
                   "etcdutl snapshot status /var/backups/etcd-2026-10-04-0600.db",
                   "etcdutl snapshot restore /tmp/s.db --data-dir /var/lib/etcd-restore",
                   "journalctl -u kubelet -n 20", "systemctl restart kubelet",
                   # macOS (batch 15)
                   "fs_usage -w -f diskio -t 10", "sysdiagnose", "powermetrics --samplers thermal -n 1",
                   "spindump 1234", "wdutil info", "periodic daily weekly monthly", "dscacheutil -flushcache",
                   "tmutil listbackups", "tmutil latestbackup", "launchctl bootout system/com.example.daemon",
                   "launchctl kickstart -k system/com.example.daemon",
                   "launchctl bootstrap system /Library/LaunchDaemons/com.example.plist",
                   "softwareupdate --install --all", "softwareupdate -ia",
                   "mdutil -i off /Volumes/Dev", "mdutil -E /",
                   # fix wave (Task 17a): the TCP and namespace spellings, netplan generate, the PostgreSQL cluster
                   # tools of postgresql-common
                   "traceroute --tcp -p 443 192.0.2.10", "traceroute -nT -p 443 192.0.2.10", "ip -netns client route",
                   "netplan generate", "pg_createcluster 16 pitr --port 5433", "pg_dropcluster 17 main --stop",
                   "pg_upgradecluster -v 17 -m upgrade --link 16 main", "kubeadm token create",
                   # review fixes: gdb attaching like strace -p; -V is no version flag for fsck and lsof; an
                   # absolute-path head is read as its name (Ruling 9 writes /usr/sbin forms)
                   "gdb -p 1234 -batch", "gdb --pid=1234", "fsck -V", "lsof -V", "/usr/sbin/fdisk -l",
                   "/sbin/blkid /dev/sdb1", "sudo -u postgres /usr/sbin/iptables -S", "echo x | /usr/sbin/wipefs -n /dev/sdb",
                   # fix wave (Task 17d): cloud-init clean (Task 14 minor; the qm and cloud-init cards say sudo)
                   "cloud-init clean --machine-id", "cloud-init clean --logs --machine-id")
        clean = ("sudo ufw status", "doas ufw status", "apt list --upgradable", "apt-get -s upgrade",
                 "apt-mark showhold", "dnf history info 42", "snap list", "snap refresh --list",
                 "journalctl --user -u app", "systemctl status nginx", "systemctl --user restart app",
                 "sysctl net.ipv4.ip_forward", "crontab -l", "mount", "mount | grep /data", "mount -t nfs4",
                 "truncate -s 0 /tmp/x", "softwareupdate -l", "log show --last 1h", "ss -tln", "df -h",
                 "kubectl get pods", "docker ps", "ping 8.8.8.8", "sudo journalctl -u app -b", "iptables -V",
                 "ufw --version", "ip netns", "ip -br addr", "ip -s link show eth0", "ip route get 203.0.113.10",
                 "sudo ip netns exec client ping -c 2 10.10.2.20", "netplan --help", "wg genkey",
                 "sudo wg show wg0", "traceroute -n 203.0.113.10",
                 "sudo iptables-legacy -S 2>/dev/null | wc -l ; sudo iptables-nft -S 2>/dev/null | wc -l",
                 "ufw --help", "certbot --version", "firewall-cmd --version", "sudo firewall-cmd --list-all",
                 "sudo cscli decisions list", "a2query -s", "dig app.example.com",
                 "sudo runuser -u postgres -- whoami", "pkexec visudo -c", "getenforce", "getsebool -a",
                 "getcap /usr/local/bin/blackbox_exporter", "id deploy", "getent group sudo docker", "last -n 10",
                 "ssh -v deploy@192.0.2.20", "ls -Z /srv/www",
                 # user-dependent, written by hand (Ruling 7): your own account or files need no root
                 "chage -l deploy", "passwd -S deploy", "faillock --user deploy", "gpasswd -d ubuntu lxd",
                 "restorecon -R /srv/www", "chown -R 999:999 /srv/shop/data",
                 "sudo execsnoop-bpfcc", "sudo timeout 10 strace -c -f -p 1234", "strace -c ls", "cat /proc/cmdline",
                 # user-dependent (Ruling 7), by hand: your own processes need no root; another user's do
                 "kill -TERM 1234", "renice -n 10 -p 1234", "taskset -cp 1234", "ps aux", "top -b -n 2 -d 1",
                 "free -h", "vmstat 1 5", "pidstat 1 5", "gdb ./app core", "lsns -t net", "pmap -x 1234",
                 "cpupower frequency-info", "ldconfig -p",
                 "systemd-run --user --unit=work ./long.sh", "sudo systemd-run --unit=backup /usr/local/bin/backup.sh",
                 # disk: read-only views any user may run, and the user-dependent tools (written by hand)
                 "swapon --show", "swapon", "swapon --show=NAME,SIZE", "cat /proc/swaps", "cat /proc/mdstat",
                 "lsblk -f", "findmnt -T /tmp", "lsattr /srv/site/index.html", "nfsstat -m", "zfs list",
                 "fuser -vm /data", "fallocate -l 2G /var/tmp/x", "iostat -xyz 1 3", "sync", "ceph --version",
                 "sudo mdadm --detail /dev/md0", "sudo swapon --show", "du -sh .", "sudo exportfs -ra",
                 # services, logs and boot (batch 8): read-only views, and the user-dependent ones (by hand)
                 "systemctl is-active nginx", "systemctl is-enabled apache2", "systemctl list-units --type=service",
                 "systemctl --failed", "systemctl cat gunicorn-app.service", "systemctl show -p NRestarts apache2",
                 "systemctl get-default", "systemctl list-timers", "systemctl --user daemon-reload",
                 "journalctl --user -n 20", "sudo journalctl -u docker -e", "sudo reboot", "doas reboot", "lsmod",
                 "loginctl", "coredumpctl list", "timedatectl", "chronyc tracking", "hostnamectl",
                 "systemd-detect-virt", "who", "logger -t myapp hello", "sudo -u deploy pm2 list",
                 "sudo systemd-run --unit=hello /usr/bin/touch /var/tmp/hello",
                 # packages and apps (batch 10): the query, list and simulate forms read; doas on Alpine
                 "apk info -W /bin/busybox", "apk list --upgradable", "apk search curl", "apk policy curl",
                 "apk version -l '<'", "doas apk add curl", "dpkg -l nginx", "dpkg -S /usr/sbin/nginx", "dpkg -L nginx",
                 "dpkg -V apache2", "dpkg-query -W openssh-server", "rpm -qa", "rpm -qf /usr/sbin/nginx",
                 "rpm -qi nginx", "rpm -qip pkg.rpm", "rpm -Va", "rpm -V nginx", "dnf history", "dnf history list",
                 "dnf check-update", "dnf list --installed", "dnf info nginx", "dnf repoquery nginx",
                 "dnf repolist -v", "apt list --installed", "apt-cache policy nginx", "apt show nginx",
                 "apt-cache madison nginx", "apt-get -s install nginx", "pro fix CVE-2024-6387 --dry-run",
                 "pro security-status", "pro status", "postconf -n", "postconf relayhost",
                 "update-alternatives --display iptables", "snap changes", "snap services amazon-ssm-agent",
                 "apt-config dump | grep Periodic", "sudo postconf -e 'relayhost = x'",
                 # databases and backups (batch 11): probes and clients that log in as a database role, not root
                 "pg_isready", "pg_lsclusters", "redis-cli ping", "xtrabackup --version", "sudo -E restic snapshots",
                 "restic -r ~/restic-repo backup ~/lab", "sudo filebeat test output", "sudo mysql -e 'SHOW BINARY LOGS;'",
                 "amtool alert query --alertmanager.url=http://127.0.0.1:9093", "liquibase list-locks",
                 # docker and containers (batch 12): docker and podman lines carry no sudo (the docker group note);
                 # a command inside a container runs as the container's user
                 "docker ps -a", "docker system df", "docker exec c1 ss -tlnp", "docker compose ps", "podman ps -a",
                 "dockerd --version", "containerd config dump", "sudo crictl ps -a", "sudo ctr namespaces ls",
                 "sudo dockerd --validate", "sudo nsenter -t 1234 -n ss -tlnp",
                 "sudo sh -c 'du -sh /var/lib/docker/containers/*/*-json.log'",
                 # kubernetes (batch 13): kubectl, helm and the GitOps CLIs use your kubeconfig, no root; a command
                 # inside a pod runs as the container's user; kubeadm's version and default printers read no node file
                 "kubectl get pods -A -o wide", "kubectl -n shop delete pod POD", "kubectl drain w1 --dry-run=client",
                 "kubectl -n kube-system exec etcd-NODE -- etcdctl endpoint health", "helm list -A",
                 "helm -n shop rollback web 12 --wait", "flux get all -A", "velero backup get", "argocd repo list",
                 "cilium status", "kubeadm version", "kubeadm version -o short", "kubeadm config images list",
                 "kubeadm config print init-defaults", "kubeadm --help", "k3s --version", "sudo k3s etcd-snapshot ls",
                 "sudo kubeadm upgrade plan", "etcdctl --endpoints=https://etcd.example.com:2379 endpoint health",
                 "etcdutl snapshot status /tmp/snap.db", "sudo etcdutl snapshot status /var/backups/etcd.db",
                 # cloud, IaC and CI (batch 14): the CLIs run as your user; the Proxmox tools run as root on the node,
                 # without sudo, so the root rule leaves them alone whatever they touch
                 "aws sts get-caller-identity", "terraform plan -out=tfplan", "ansible all -m ansible.builtin.ping",
                 "git log --oneline -10", "glab auth status", "multipass list", "qm config 9000",
                 "qm set 9000 --boot order=scsi0", "pct config 120", "pct exec 120 -- docker info", "pvecm status",
                 "pveum acl list", "proxmox-backup-manager garbage-collection status store1", "pvesm status",
                 "pvesh get /nodes", "vzdump 101 --dumpdir /var/lib/vz/dump",
                 # macOS (batch 15): the read-only views; your own launchd domain; Windows lines carry no sudo
                 "sudo fs_usage -w -f diskio -t 10", "sudo wdutil info", "dscacheutil -q host -a name x",
                 "tmutil listlocalsnapshots /", "tmutil status", "launchctl print system/com.openssh.sshd",
                 "launchctl list", "launchctl disable gui/501/com.example.agent", "pmset -g assertions",
                 "networkQuality", "sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder",
                 "mdutil -s /", "sudo mdutil -i off /Volumes/Dev", "sudo mdutil -E /",
                 "Get-Service MSSQLSERVER", "sc.exe qc MSSQLSERVER", "chkdsk D:", "nltest /dsgetdc:corp.local",
                 # fix wave (Task 17a): Rosetta (Apple's article runs it without sudo); kubeadm's random values and
                 # file converters; a tool's version or help; Proxmox's corosync tool (root on the node)
                 "softwareupdate --install-rosetta", "softwareupdate --install-rosetta --agree-to-license",
                 "kubeadm token generate", "kubeadm certs certificate-key", "kubeadm config validate --config k.yaml",
                 "kubeadm config migrate --old-config old.yaml --new-config new.yaml", "kubeadm help",
                 "pg_lsclusters", "pg_createcluster --help", "lvs --version", "corosync-cfgtool -s",
                 "sudo pg_createcluster 16 pitr --port 5433", "sudo gdb -p 1234 -batch", "e2fsck -V", "sudo /usr/sbin/fdisk -l",
                 "/usr/bin/ls /var/log",
                 # fix wave (Task 17d): cloud-init's status reads; the clean form under sudo
                 "cloud-init status --wait", "sudo cloud-init clean --machine-id")
        for cmd in flagged:
            with self.subTest(cmd=cmd):
                self.assertTrue(any(needs_root(w) and not r for w, r in runs(cmd)), "not flagged")
        for cmd in clean:
            with self.subTest(cmd=cmd):
                self.assertFalse(any(needs_root(w) and not r for w, r in runs(cmd)), "flagged")

    def test_postgres_rule(self):
        def pg(cmd):
            return [n for n, *_ in pg_findings("x.md", f"### pg — x\nMatch: pg\n\n```bash\n{cmd}\n```\n")]
        for cmd in ("sudo -u postgres pg_dump appdb", "sudo -u postgres psql -c 'SELECT 1'",
                    "psql -h db.internal -U app appdb", "psql postgresql://app@db/appdb",
                    "doas -u postgres pgbackrest info", "sudo -u postgres createdb -O app benchdb",
                    "pgbench -h 127.0.0.1 -U app -i benchdb", "sudo -u postgres pg_dumpall --globals-only",
                    "pg_dump --version", "psql -V", "pg_restore --help"):
            with self.subTest(cmd=cmd):
                self.assertEqual(pg(cmd), [])
        for cmd in ("pg_dump appdb", "sudo pg_dump appdb", "sudo -u app psql", "pgbackrest info",
                    "pg_ctlcluster 16 main status", "vacuumdb --all --analyze-in-stages", "createdb appdb_restore",
                    "pgbench -i benchdb"):
            with self.subTest(cmd=cmd):
                self.assertEqual(pg(cmd), [5])

    def test_users_and_pipes(self):
        self.assertEqual([(w[0], u) for w, u in users("sudo -u postgres psql | sudo tee x | grep y")],
                         [("psql", "postgres"), ("tee", "root"), ("grep", None)])
        self.assertEqual([(w[0], u) for w, u in users("sudo qm config 101")], [("qm", "root")])
        self.assertTrue(has_pipe("ss -tln | grep 443"))
        self.assertFalse(has_pipe("grep -E 'a|b' f"))
        self.assertFalse(has_pipe("a || b"))

    def test_prose_spans(self):
        # RED: a copyable span in Safety, a Meaning cell and Next step; GREEN: its sudo form, the "Compared with"
        # label, the Read line (read once, as "read"), a bare `dmesg` mention, a bare flag
        self.assertEqual([(n, kind, cmd) for n, kind, _, cmd, _ in root_findings("x.md", PROSE_CARD)],
                         [(6, "prose", "dnf install x"), (12, "read", "ss -ltnp"), (16, "prose", "dmesg -T"),
                          (18, "prose", "dnf install x")])
        self.assertEqual([(n, cmd) for n, _, cmd in prose_places("x.md", PROSE_CARD)],
                         [(6, "dnf install x"), (10, "sudo ss -ltnp"), (16, "dmesg -T"), (18, "dnf install x"),
                          (18, "sudo dnf install y")])
        # the places() list the other rules read is unchanged: prose is read by the sudo rule only
        self.assertNotIn("prose", {kind for _, kind, _, _ in places("x.md", PROSE_CARD)})

    def test_runnable_spans(self):
        # every command of a span counts (|, &&, ;, sh -c), quotes keep their |; a one-word view only after →
        for span, before, want in (("dmesg -T", "", True), ("dmesg | tail", "", True), ("ss && dmesg -T", "", True),
                                   ("ss; lvs", "", True), ("grep -E 'a|b' f", "", True),
                                   ("sudo sh -c 'zcat -f /var/log/syslog*'", "", True), ("dmesg", "", False),
                                   ("-p", "", False), ("vgs", "disk full → ", True), ("vgs", "`pvs`, ", False),
                                   ("growpart", "disk grew → ", False), ("spindump", "frozen → `sample` or ", True),
                                   ("vgs", "→ `growpart`, then ", True), ("fs_usage", "busy disk → ", True),
                                   ("vgs", "→ fix it, then ", False), ("/usr/sbin/fdisk -l", "", True)):
            with self.subTest(span=span, before=before):
                self.assertEqual(_runnable(span, before), want)
        card = ("# T\n\n### t — x\nMatch: t\nSafety: read-only\n\n**In one line:** `pvs`, `vgs` and `lvs` list LVM.\n\n"
                "**Read the command:** `sudo vgs`\n\n**Next step:** VFree 0 → `vgs`; logs → `ss && dmesg -T`.\n")
        self.assertEqual([(n, kind, cmd) for n, kind, _, cmd, _ in root_findings("x.md", card)],
                         [(11, "prose", "vgs"), (11, "prose", "ss && dmesg -T")])

    def test_part_rows_inside_the_read_line(self):
        # wrappers are stripped and the head kept for every Read line: `modprobe br_netfilter` under `sudo modprobe
        # br_netfilter` is a run of the Read line; `sudo modprobe -r x` is a command of its own
        card = ("# T\n\n### m — x\nMatch: modprobe\nSafety: changes state\n\n**In one line:** `m`.\n\n"
                "**Read the command:** `sudo modprobe br_netfilter`\n\n| Part | Meaning |\n|---|---|\n"
                "| `modprobe br_netfilter` | load it |\n| `modprobe -r br_netfilter` | unload it |\n")
        self.assertEqual(_read_run("sudo modprobe br_netfilter"), ["modprobe", "br_netfilter"])
        self.assertEqual(_read_run("sudo -u postgres psql -c 'SELECT 1' | head"),
                         ["psql", "-c", "SELECT 1", "|", "head"])
        self.assertEqual([(n, kind, cmd) for n, kind, _, cmd in places("x.md", card)],
                         [(9, "read", "sudo modprobe br_netfilter"), (14, "part", "modprobe -r br_netfilter")])

    def test_start_findings(self):
        card = ("# T\n\n### r — x\nMatch: r\nSafety: changes state\n\n**In one line:** `r`.\n\n"
                "**Start with:** `sudo nginx -t`\nsyntax is ok.\n\n"
                "**Read the command:** `sudo systemctl reload nginx`\n\n"
                "### m — x\nMatch: m\nSafety: read-only\n\n**In one line:** `m`.\n\n"
                "**Start with:** `lsmod | grep br`\none line.\n\n**Read the command:** `lsmod`\n")
        self.assertEqual([(n, card, what.split(" (")[0]) for n, card, _, what in start_findings("x.md", card)],
                         [(9, "r", "the Start command is heavier than the Read one"),
                          (20, "m", "the Start command is heavier than the Read one")])
        allow = {("x.md", "r", "sudo nginx -t"): "why", ("x.md", "m", "lsmod | grep br"): "why"}
        self.assertEqual(start_findings("x.md", card, check_first=allow), [])
        piped = card.replace("`lsmod`\n", "`lsmod -x`\n")         # as heavy as the Start: the pipe rule speaks
        self.assertEqual([w for *_, w in start_findings("x.md", piped, check_first={})][1:],
                         ["a pipe in Start, none in Read"])

    def test_label_findings(self):
        # PAIR_CARD's indented label (line 22) and the one without a colon (line 23) are near misses
        self.assertEqual([n for n, _ in label_findings("x.md", PAIR_CARD)], [22, 23])
        text = ("**Start with:** `ss`\nStart with the plain form.\n*Start with:* `ss`\n- **start with:** `ss`\n"
                "> Starts with `ss`\nStart with `ss`, then read it.\n")
        self.assertEqual([n for n, _ in label_findings("x.md", text)], [3, 4, 5, 6])

    def test_note_findings(self):
        docker = ("# Docker\n\nThese need the docker group or sudo.\n\n### docker ps — x\nMatch: docker ps\n"
                  "Safety: read-only\n\n**In one line:** `d`.\n\n**Read the command:** `sudo docker ps -a`\n")
        self.assertEqual([n for n, _ in note_findings(DOCKER_FILE, docker)], [11])
        self.assertEqual([n for n, _ in note_findings(DOCKER_FILE, docker.replace("docker group", "group"))], [1, 11])
        cloud = ("# Cloud\n\nRun these as root on the Proxmox node.\n\n### qm — x\nMatch: qm\nSafety: read-only\n\n"
                 "**In one line:** `qm`.\n\n**Read the command:** `sudo qm config 9000`\n")
        self.assertEqual([n for n, _ in note_findings(CLOUD_FILE, cloud)], [5, 11])
        fixed = cloud.replace("Safety: read-only", "Safety: read-only · run as root on the node")
        fixed = fixed.replace("sudo qm", "qm")
        self.assertEqual(note_findings(CLOUD_FILE, fixed), [])
        self.assertEqual([n for n, _ in note_findings(CLOUD_FILE, fixed.replace("Proxmox node", "node"))], [1])
        # prose: a Proxmox span with sudo is flagged anywhere (Next step, Trap); a docker span with sudo in prose is a
        # mention (the note, the per-user login Trap) and is not
        prose = fixed + "\n**Next step:** → `sudo qm unlock 101`, `pct config 120`.\n"
        self.assertEqual([n for n, _ in note_findings(CLOUD_FILE, prose)], [13])
        self.assertEqual(note_findings(DOCKER_FILE, docker.replace("sudo docker ps -a", "docker ps -a")
                                       + "\n**Trap:** a login as `ops` does not help `sudo docker ps`.\n"), [])

    def test_mtr_findings(self):
        # the Prefer row (line 5) and the Read line (15) run the report with -z; the Next step's `-rwbzc 100` is no
        # command (the literal check in test_mtr covers it)
        self.assertEqual([n for n, _ in mtr_findings(NETWORK_FILE, MTR_CARD_TODAY)], [5, 15])
        fixed = MTR_CARD_TODAY.replace("-rwbzc", "-rwbc")
        fixed = fixed.replace("`mtr -rwbc 100 8.8.8.8` | ping", "`mtr 8.8.8.8` | ping")
        self.assertEqual(mtr_findings(NETWORK_FILE, fixed), [])
        self.assertTrue(_mtr_z(["mtr", "-r", "-z", "-c", "10", "h"]))
        self.assertFalse(_mtr_z(["mtr", "-z", "h"]))                 # the live view with AS numbers: an extra

    def test_sc_findings(self):
        text = ("# W\n\nUse `sc qc Spooler` or `sc.exe qc Spooler`.\n\n```powershell\nsc query Spooler\n"
                "sc.exe query Spooler\n```\n\n```cmd\nsc query Spooler\n```\n")
        self.assertEqual(sc_findings(WINDOWS_FILE, text), [(3, "sc qc Spooler"), (6, "sc query Spooler")])

    def test_output_sudo_findings(self):
        text = ("# T\n\n```\n$ sudo systemctl restart nginx\nsudo systemctl restart nginx\nsudo:x:27:ops\n```\n\n"
                "```bash\nsudo systemctl status nginx\n```\n")
        self.assertEqual(output_sudo_findings("x.md", text), [(5, "sudo systemctl restart nginx")])

    def test_apk_findings(self):
        text = ("# T\n\n### a — x\nMatch: a\nSafety: changes state\n\n**In one line:** `a`.\n\n"
                "**Read the command:** `apk info -W /bin/busybox`\n\n**Next step:** `sudo apk add curl`, "
                "`doas apk add curl`, `apk add curl`, `sudo sh -c 'apk add curl'`, `doas sh -c 'apk add curl'`.\n\n"
                "```\nalpine:~# apk add curl\n$ sudo apk del curl\n```\n")
        self.assertEqual([(n, kind, cmd) for n, kind, cmd in apk_findings("x.md", text)],
                         [(11, "prose", "sudo apk add curl"), (11, "prose", "apk add curl"),
                          (11, "prose", "sudo sh -c 'apk add curl'"), (15, "fence", "sudo apk del curl")])

    def test_cells_keep_pipes_in_code(self):
        self.assertEqual(cells("| `| grep -v 127.0.0.1` | a pipe |"), ["`| grep -v 127.0.0.1`", "a pipe"])
        self.assertEqual(cells("| `a` \\| b | c |"), ["`a` | b", "c"])


if __name__ == "__main__":
    unittest.main()
