# Command pieces: sources for the added table rows

Rows added to `commands/*.md` on 22 December 2026, so that the options in a "Read the command" line have a row. Pages read the same day.

| Row | Card | Source |
|---|---|---|
| `--plain` | declare / mapfile | <https://man7.org/linux/man-pages/man1/systemctl.1.html>: list instead of a tree, bullet circles omitted |
| `-xdev`, `-printf '%s\t%p\n'` | column / paste / numfmt | <https://man7.org/linux/man-pages/man1/find.1.html>: `-xdev` does not descend into other devices; `%s` is the size in bytes |
| `--app app` | opentelemetry-instrument | <https://flask.palletsprojects.com/en/stable/cli/>: `--app` says how to load the application |
| `-ano`, `-p tcp` | findstr / Get-Content | <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat>: `-a`, `-o` (process ID), `-p Protocol` |
| `-r` (jq) | terraform | <https://jqlang.org/manual/>: `--raw-output / -r` writes strings without JSON formatting |

The other added rows repeat what the same card or its sibling card already says (`sudo -E`, `sudo -u postgres`, `--format`, `-w '%{http_code}\n'`, `tail -5`, `head -20`).

## Options that take a value

`cmdPieces` calls a word "value" after an option only when that option takes one. This is the list behind `tests/option_values.py`: every option in a "Read the command" line of a card that is followed by its value, and the official page that documents it. Pages read on 22 December 2026 (Debian 13 manual pages, the project's own documentation, or its source where the page does not list the option; the macOS manual pages are read from copies, because Apple publishes none). Two notes: `--max-results` of `aws cloudtrail lookup-events` works but is not documented for the CLI (its guide writes `--max-items`; the CLI source, `awscli/customizations/paginate.py`, marks it as undocumented), and after `nsenter` and `ltrace` the options belong to the command they run (`ping`, `tcpdump`, `curl`).

| Command | Options | Page |
|---|---|---|
| Get-CimInstance | `-Filter` | <https://learn.microsoft.com/en-us/powershell/module/cimcmdlets/get-ciminstance?view=powershell-7.6> |
| Get-Counter | `-MaxSamples`, `-SampleInterval` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-counter?view=powershell-7.6> |
| Get-NetTCPConnection | `-State` | <https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-nettcpconnection?view=windowsserver2025-ps> |
| Get-WinEvent | `-MaxEvents` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-7.6> |
| Invoke-Command | `-ComputerName` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/invoke-command?view=powershell-7.6> |
| New-NetFirewallRule | `-Action`, `-Direction`, `-DisplayName`, `-LocalPort`, `-Protocol`, `-RemoteAddress` | <https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule?view=windowsserver2025-ps> |
| Resolve-DnsName | `-Server` | <https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname?view=windowsserver2025-ps> |
| Select | `-First` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-object?view=powershell-7.6> |
| Select-Object | `-First` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-object?view=powershell-7.6> |
| Test-NetConnection | `-Port` | <https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps> |
| Get-ChildItem | `-EA` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters?view=powershell-7.6> |
| Get-ChildItem | `-LiteralPath` | <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-7.6> |
| ab | `-H`, `-c`, `-n` | <https://manpages.debian.org/trixie/apache2-utils/ab.1.en.html> |
| ansible | `-a`, `-m` | <https://docs.ansible.com/projects/ansible/latest/cli/ansible.html> |
| ansible-inventory | `--host`, `-i` | <https://docs.ansible.com/projects/ansible/latest/cli/ansible-inventory.html> |
| ansible-playbook | `--limit`, `--tags` | <https://docs.ansible.com/projects/ansible/latest/cli/ansible-playbook.html> |
| ansible-vault rekey | `--new-vault-id`, `--vault-id` | <https://docs.ansible.com/projects/ansible/latest/cli/ansible-vault.html> |
| argocd add | `--name`, `--password`, `--type`, `--username` | <https://argo-cd.readthedocs.io/en/stable/user-guide/commands/argocd_repo_add/> |
| arping | `-I` | <https://man7.org/linux/man-pages/man8/arping.8.html> |
| arping | `-c` | <https://manpages.debian.org/trixie/arping/arping.8.en.html> |
| atopsar | `-b`, `-e`, `-r` | <https://manpages.debian.org/trixie/atop/atopsar.1.en.html> |
| auditctl | `-k`, `-p`, `-w` | <https://manpages.debian.org/trixie/auditd/auditctl.8.en.html> |
| ausearch | `--start`, `-k` | <https://manpages.debian.org/trixie/auditd/ausearch.8.en.html> |
| aws | `--endpoint-url`, `--region` | <https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html> |
| aws describe-events | `--duration`, `--output`, `--query`, `--source-identifier`, `--source-type` | <https://docs.aws.amazon.com/cli/latest/reference/rds/describe-events.html> |
| aws describe-instance-status | `--instance-ids`, `--output`, `--query` | <https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-instance-status.html> |
| aws describe-target-health | `--output`, `--query`, `--target-group-arn` | <https://docs.aws.amazon.com/cli/latest/reference/elbv2/describe-target-health.html> |
| aws get-caller-identity | `--output`, `--query` | <https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html> |
| aws get-cost-and-usage | `--granularity`, `--group-by`, `--metrics`, `--output`, `--query`, `--time-period` | <https://docs.aws.amazon.com/cli/latest/reference/ce/get-cost-and-usage.html> |
| aws get-metric-statistics | `--dimensions`, `--end-time`, `--metric-name`, `--namespace`, `--output`, `--period`, `--start-time`, `--statistics` | <https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/get-metric-statistics.html> |
| aws list-object-versions | `--bucket`, `--prefix`, `--query` | <https://docs.aws.amazon.com/cli/latest/reference/s3api/list-object-versions.html> |
| aws lookup-events | `--lookup-attributes`, `--max-results`, `--output`, `--query` | <https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/lookup-events.html> |
| aws simulate-principal-policy | `--action-names`, `--output`, `--policy-source-arn`, `--query`, `--resource-arns` | <https://docs.aws.amazon.com/cli/latest/reference/iam/simulate-principal-policy.html> |
| aws start-session | `--document-name`, `--parameters`, `--target` | <https://docs.aws.amazon.com/cli/latest/reference/ssm/start-session.html> |
| aws tail | `--filter-pattern`, `--since` | <https://docs.aws.amazon.com/cli/latest/reference/logs/tail.html> |
| aws update-kubeconfig | `--name`, `--region` | <https://docs.aws.amazon.com/cli/latest/reference/eks/update-kubeconfig.html> |
| certbot | `--cert-name`, `-d` | <https://manpages.debian.org/trixie/certbot/certbot.1.en.html> |
| conntrack | `--dport`, `-p` | <https://manpages.debian.org/trixie/conntrack/conntrack.8.en.html> |
| cosign verify | `--key` | <https://raw.githubusercontent.com/sigstore/cosign/main/doc/cosign_verify.md> |
| crictl ps | `--name` | <https://raw.githubusercontent.com/kubernetes-sigs/cri-tools/master/cmd/crictl/container.go> |
| crontab | `-u` | <https://manpages.debian.org/trixie/cron/crontab.1.en.html> |
| cscli decisions | `--ip`, `-o` | <https://docs.crowdsec.net/docs/cscli/cscli_decisions_list/> |
| ctr | `-n` | <https://raw.githubusercontent.com/containerd/containerd/main/cmd/ctr/app/main.go> |
| curl | `--resolve`, `-m`, `-o`, `-w` | <https://manpages.debian.org/trixie/curl/curl.1.en.html> |
| curl.exe | `-o`, `-w` | <https://curl.se/docs/manpage.html> |
| date | `-d` | <https://manpages.debian.org/trixie/coreutils/date.1.en.html> |
| df | `-x` | <https://manpages.debian.org/trixie/coreutils/df.1.en.html> |
| docker build | `-t` | <https://docs.docker.com/reference/cli/docker/buildx/build/> |
| docker deploy | `-c` | <https://docs.docker.com/reference/cli/docker/stack/deploy/> |
| docker events | `--filter`, `--since` | <https://docs.docker.com/reference/cli/docker/system/events/> |
| docker history | `--format` | <https://docs.docker.com/reference/cli/docker/image/history/> |
| docker info | `--format` | <https://docs.docker.com/reference/cli/docker/system/info/> |
| docker login | `-u` | <https://docs.docker.com/reference/cli/docker/login/> |
| docker logs | `--tail` | <https://docs.docker.com/reference/cli/docker/container/logs/> |
| docker ls | `-f` | <https://docs.docker.com/reference/cli/docker/volume/ls/> |
| docker ps | `--format` | <https://docs.docker.com/reference/cli/docker/container/ls/> |
| docker run | `--env-file`, `--log-opt`, `--name`, `--restart`, `-p` | <https://docs.docker.com/reference/cli/docker/container/run/> |
| docker stats | `--format` | <https://docs.docker.com/reference/cli/docker/container/stats/> |
| docker stop | `-t` | <https://docs.docker.com/reference/cli/docker/container/stop/> |
| docker swarm | `--advertise-addr`, `--default-addr-pool`, `--default-addr-pool-mask-length` | <https://docs.docker.com/reference/cli/docker/swarm/init/> |
| docker top | `-o` | <https://docs.docker.com/reference/cli/docker/container/top/> |
| docker update | `--availability` | <https://docs.docker.com/reference/cli/docker/node/update/> |
| docker update | `--memory-swap`, `-m` | <https://docs.docker.com/reference/cli/docker/container/update/> |
| dockerd | `--config-file` | <https://docs.docker.com/reference/cli/dockerd/> |
| du | `-d` | <https://manpages.debian.org/trixie/coreutils/du.1.en.html> |
| etcdctl | `-w` | <https://raw.githubusercontent.com/etcd-io/etcd/main/etcdctl/README.md> |
| etcdutl snapshot | `--data-dir` | <https://raw.githubusercontent.com/etcd-io/etcd/main/etcdutl/README.md> |
| find | `-printf`, `-size`, `-type` | <https://manpages.debian.org/trixie/findutils/find.1.en.html> |
| findmnt | `-T`, `-o` | <https://manpages.debian.org/trixie/util-linux/findmnt.8.en.html> |
| flux get | `--status-selector` | <https://fluxcd.io/flux/cmd/flux_get_all/> |
| fs_usage | `-f`, `-t` | <https://ss64.com/mac/fs_usage.html> |
| fuser | `-m` | <https://manpages.debian.org/trixie/psmisc/fuser.1.en.html> |
| gdb | `-ex`, `-p` | <https://sourceware.org/gdb/current/onlinedocs/gdb.html/File-Options.html> |
| git | `-C` | <https://manpages.debian.org/trixie/git-man/git.1.en.html> |
| git branch | `--contains` | <https://manpages.debian.org/trixie/git-man/git-branch.1.en.html> |
| git filter-repo | `--path` | <https://manpages.debian.org/trixie/git-filter-repo/git-filter-repo.1.en.html> |
| git log | `--since` | <https://manpages.debian.org/trixie/git-man/git-log.1.en.html> |
| gitlab-runner register | `--docker-image`, `--executor`, `--name`, `--token`, `--url` | <https://docs.gitlab.com/runner/commands/> |
| haproxy | `-f` | <https://manpages.debian.org/trixie/haproxy/haproxy.1.en.html> |
| head | `-n` | <https://manpages.debian.org/trixie/coreutils/head.1.en.html> |
| helm | `-n` | <https://helm.sh/docs/helm/helm/> |
| helm pull | `--version` | <https://helm.sh/docs/helm/helm_pull/> |
| helm upgrade | `--timeout`, `-f` | <https://helm.sh/docs/helm/helm_upgrade/> |
| iftop | `-i` | <https://manpages.debian.org/trixie/iftop/iftop.8.en.html> |
| iftop | `-s` | <https://code.blinkace.com/pdw/iftop/-/raw/master/options.c> |
| install | `-m` | <https://manpages.debian.org/trixie/coreutils/install.1.en.html> |
| iotop | `-d`, `-n` | <https://manpages.debian.org/trixie/iotop-c/iotop.8.en.html> |
| iperf3 | `-c` | <https://manpages.debian.org/trixie/iperf3/iperf3.1.en.html> |
| iptables | `--ctdir`, `--ctorigdstport`, `-I`, `-i`, `-j`, `-m`, `-p`, `-s`, `-t` | <https://manpages.debian.org/trixie/iptables/iptables-extensions.8.en.html> |
| iptables | `-L` | <https://manpages.debian.org/trixie/iptables/iptables.8.en.html> |
| journalctl | `--since`, `-p` | <https://man7.org/linux/man-pages/man1/journalctl.1.html> |
| journalctl | `-u` | <https://manpages.debian.org/trixie/systemd/journalctl.1.en.html> |
| k6 run | `--duration`, `--vus` | <https://grafana.com/docs/k6/latest/using-k6/k6-options/reference/> |
| kubeadm token | `--ttl` | <https://kubernetes.io/docs/reference/setup-tools/kubeadm/kubeadm-token/> |
| kubectl | `-n` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl/> |
| kubectl apply | `-f` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_apply/> |
| kubectl auth | `-n` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl/> |
| kubectl create | `-o` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_configmap/> |
| kubectl get | `--field-selector`, `-l`, `-n`, `-o` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_get/> |
| kubectl logs | `-c` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/> |
| kubectl patch | `-p` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_patch/> |
| kubectl top | `-n` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl/> |
| kubectl view | `-o` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_config/kubectl_config_view/> |
| last | `-n` | <https://manpages.debian.org/trixie/wtmpdb/last.1.en.html> |
| log show | `--last`, `--predicate` | <https://ss64.com/mac/log.html> |
| logger | `-p`, `-t` | <https://manpages.debian.org/trixie/bsdutils/logger.1.en.html> |
| logman create | `-c`, `-f`, `-max`, `-o`, `-si` | <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/logman-create-counter> |
| lsblk | `-o` | <https://manpages.debian.org/trixie/util-linux/lsblk.8.en.html> |
| ltrace | `-e`, `-so` | <https://manpages.debian.org/trixie/ltrace/ltrace.1.en.html> |
| lvextend | `-l` | <https://manpages.debian.org/trixie/lvm2/lvextend.8.en.html> |
| mongosh | `--authenticationDatabase`, `--eval`, `-u` | <https://www.mongodb.com/docs/mongodb-shell/reference/options/> |
| mpstat | `-P` | <https://manpages.debian.org/trixie/sysstat/mpstat.1.en.html> |
| mtr | `-c` | <https://manpages.debian.org/trixie/mtr-tiny/mtr.8.en.html> |
| multipass launch | `--cpus`, `--disk`, `--memory`, `--name` | <https://canonical.com/multipass/docs/latest/reference/command-line-interface/launch/> |
| mysql | `-e` | <https://dev.mysql.com/doc/refman/8.4/en/mysql-command-options.html> |
| nc | `-w` | <https://manpages.debian.org/trixie/netcat-openbsd/nc.1.en.html> |
| needrestart | `-r` | <https://manpages.debian.org/trixie/needrestart/needrestart.1.en.html> |
| netstat | `-p` | <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat> |
| nettop | `-m` | <https://keith.github.io/xcode-man-pages/nettop.1.html> |
| networksetup | `-getdnsservers` | <https://ss64.com/mac/networksetup.html> |
| nmap | `-p` | <https://manpages.debian.org/trixie/nmap/nmap.1.en.html> |
| nmcli | `-f` | <https://manpages.debian.org/trixie/network-manager/nmcli.1.en.html> |
| node | `-e` | <https://nodejs.org/api/cli.html> |
| nsenter | `-c` | <https://man7.org/linux/man-pages/man8/ping.8.html> |
| nsenter | `-ni`, `-t` | <https://manpages.debian.org/trixie/util-linux/nsenter.1.en.html> |
| openssl | `-ext` | <https://manpages.debian.org/trixie/openssl/openssl-x509.1ssl.en.html> |
| openssl s_client | `-connect`, `-servername` | <https://manpages.debian.org/trixie/openssl/openssl-s_client.1ssl.en.html> |
| openssl verify | `-CAfile`, `-untrusted` | <https://manpages.debian.org/trixie/openssl/openssl-verify.1ssl.en.html> |
| openssl x509 | `-ext`, `-in` | <https://manpages.debian.org/trixie/openssl/openssl-x509.1ssl.en.html> |
| opentelemetry-instrument | `--app`, `--port` | <https://flask.palletsprojects.com/en/stable/cli/> |
| pathping | `-q` | <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/pathping> |
| patronictl | `-c` | <https://patroni.github.io/latest/patronictl.html> |
| perf record | `-F`, `-o`, `-p` | <https://manpages.debian.org/trixie/linux-perf/perf-record.1.en.html> |
| perf top | `-p` | <https://manpages.debian.org/trixie/linux-perf/perf-top.1.en.html> |
| pg_basebackup | `-D`, `-c` | <https://www.postgresql.org/docs/current/app-pgbasebackup.html> |
| pg_dump | `-f` | <https://www.postgresql.org/docs/current/app-pgdump.html> |
| pg_isready | `-h`, `-p` | <https://www.postgresql.org/docs/current/app-pg-isready.html> |
| pg_restore | `-d`, `-j` | <https://manpages.debian.org/trixie/postgresql-client-17/pg_restore.1.en.html> |
| pgbench | `-T`, `-U`, `-c`, `-h`, `-j` | <https://www.postgresql.org/docs/current/pgbench.html> |
| ping | `-c`, `-i` | <https://manpages.debian.org/trixie/inetutils-ping/ping.1.en.html> |
| pm2 restart | `--only` | <https://pm2.keymetrics.io/docs/usage/application-declaration/> |
| podman ps | `--format` | <https://docs.podman.io/en/latest/markdown/podman-ps.1.html> |
| psql | `-c` | <https://www.postgresql.org/docs/current/app-psql.html> |
| pt-query-digest | `--limit`, `--since` | <https://manpages.debian.org/trixie/percona-toolkit/pt-query-digest.1p.en.html> |
| pveum aclmod | `-role`, `-token` | <https://pve.proxmox.com/pve-docs/pveum.1.html> |
| pvs | `-o` | <https://manpages.debian.org/trixie/lvm2/pvs.8.en.html> |
| py-spy record | `--duration` | <https://raw.githubusercontent.com/benfred/py-spy/master/src/config.rs> |
| py-spy record | `--pid`, `-o` | <https://raw.githubusercontent.com/benfred/py-spy/master/README.md> |
| python3 | `-m` | <https://manpages.debian.org/trixie/python3-minimal/python3.1.en.html> |
| qm set | `--boot`, `--ide2`, `--serial0`, `--vga` | <https://pve.proxmox.com/pve-docs/qm.1.html> |
| redis-cli | `-h`, `-p` | <https://redis.io/docs/latest/develop/tools/cli/> |
| renice | `-n` | <https://manpages.debian.org/trixie/bsdutils/renice.1.en.html> |
| restic backup | `--exclude`, `--tag` | <https://restic.readthedocs.io/en/stable/040_backup.html> |
| restic restore | `--include`, `--target` | <https://restic.readthedocs.io/en/stable/050_restore.html> |
| restic restore | `--tag` | <https://restic.readthedocs.io/en/stable/manual_rest.html> |
| restic snapshots | `--latest` | <https://raw.githubusercontent.com/restic/restic/master/cmd/restic/cmd_snapshots.go> |
| runuser | `-u` | <https://manpages.debian.org/trixie/util-linux/runuser.1.en.html> |
| sar | `-e`, `-f`, `-s` | <https://manpages.debian.org/trixie/sysstat/sar.1.en.html> |
| semanage fcontext | `-t` | <https://manpages.debian.org/trixie/policycoreutils-python-utils/semanage-fcontext.8.en.html> |
| set | `-o` | <https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html> |
| smem | `-s` | <https://manpages.debian.org/trixie/smem/smem.8.en.html> |
| sqlcmd | `-Q`, `-S` | <https://learn.microsoft.com/en-us/sql/tools/sqlcmd/sqlcmd-utility?view=sql-server-ver17> |
| ssh | `-o` | <https://manpages.debian.org/trixie/openssh-client/ssh.1.en.html> |
| ssh-copy-id | `-i` | <https://manpages.debian.org/trixie/openssh-client/ssh-copy-id.1.en.html> |
| ssh-keygen | `-t` | <https://manpages.debian.org/trixie/openssh-client/ssh-keygen.1.en.html> |
| stat | `-c` | <https://manpages.debian.org/trixie/coreutils/stat.1.en.html> |
| strace | `-p`, `-s` | <https://manpages.debian.org/trixie/strace/strace.1.en.html> |
| stress-ng | `--timeout`, `--vm`, `--vm-bytes` | <https://manpages.debian.org/trixie/stress-ng/stress-ng.1.en.html> |
| sudo | `-u` | <https://manpages.debian.org/trixie/sudo-ldap/sudo.8.en.html> |
| syft scan | `-o` | <https://raw.githubusercontent.com/anchore/syft/main/README.md> |
| sysctl | `-w` | <https://manpages.debian.org/trixie/procps/sysctl.8.en.html> |
| systemctl show | `-p` | <https://manpages.debian.org/trixie/systemctl/systemctl.1.en.html> |
| systemd-cgtop | `--depth`, `-d`, `-n` | <https://man7.org/linux/man-pages/man1/systemd-cgtop.1.html> |
| tail | `-n` | <https://manpages.debian.org/trixie/coreutils/tail.1.en.html> |
| tar | `-C`, `-f` | <https://manpages.debian.org/trixie/tar/tar.1.en.html> |
| tcpdump | `-c`, `-i` | <https://manpages.debian.org/trixie/tcpdump/tcpdump.8.en.html> |
| top | `-d` | <https://man7.org/linux/man-pages/man1/top.1.html> |
| top | `-n`, `-o` | <https://manpages.debian.org/trixie/procps/top.1.en.html> |
| trivy image | `--severity` | <https://trivy.dev/docs/latest/references/configuration/cli/trivy_image/> |
| truncate | `-s` | <https://manpages.debian.org/trixie/coreutils/truncate.1.en.html> |
| tshark | `-T`, `-Y`, `-e`, `-r` | <https://manpages.debian.org/trixie/tshark/tshark.1.en.html> |
| turbostat | `--interval`, `--show` | <https://manpages.debian.org/trixie/linux-cpupower/turbostat.8.en.html> |
| update-alternatives | `--display` | <https://manpages.debian.org/trixie/dpkg/update-alternatives.1.en.html> |
| useradd | `--home-dir`, `--shell` | <https://manpages.debian.org/trixie/passwd/useradd.8.en.html> |
| usermod | `-G` | <https://manpages.debian.org/trixie/passwd/usermod.8.en.html> |
| velero restore | `--from-backup`, `--namespace-mappings` | <https://velero.io/docs/main/restore-reference/> |
| visudo | `-f` | <https://manpages.debian.org/trixie/sudo/visudo.8.en.html> |
| vnstat | `-i` | <https://manpages.debian.org/trixie/vnstat/vnstat.1.en.html> |
| wget | `-T` | <https://manpages.debian.org/trixie/wget/wget.1.en.html> |
| zabbix_get | `-k`, `-s` | <https://manpages.debian.org/trixie/zabbix-server-mysql/zabbix_get.1.en.html> |
| zfs list | `-o` | <https://manpages.debian.org/trixie/zfs-fuse/zfs.8.en.html> |

These options take no value; the word after them is what the command works on:

| Command | Option | Page |
|---|---|---|
| tracepath | `-n` | <https://man7.org/linux/man-pages/man8/tracepath.8.html> |
| pstree | `-aps` | <https://manpages.debian.org/trixie/psmisc/pstree.1.en.html> |
| mdadm | `--detail` | <https://man7.org/linux/man-pages/man8/mdadm.8.html> |
| fdisk | `-l` | <https://man7.org/linux/man-pages/man8/fdisk.8.html> |
| chage | `-l` | <https://man7.org/linux/man-pages/man1/chage.1.html> |
| restorecon | `-R` | <https://man7.org/linux/man-pages/man8/restorecon.8.html> |
| gpg | `--show-keys` | <https://www.gnupg.org/documentation/manuals/gnupg/Operational-GPG-Commands.html> |
| sops | `-i` | <https://raw.githubusercontent.com/getsops/sops/main/cmd/sops/main.go>: "write output back to the same file" |
| vault kv get | `-mount=secret` (its value is behind the `=`) | <https://developer.hashicorp.com/vault/docs/commands/kv/get> |
| ss | `-Htn` | <https://man7.org/linux/man-pages/man8/ss.8.html> |
| mapfile | `-t` | <https://man7.org/linux/man-pages/man1/bash.1.html> |
| docker compose logs | `-f` | <https://docs.docker.com/reference/cli/docker/compose/logs/> |
