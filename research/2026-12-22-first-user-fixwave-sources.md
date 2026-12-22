# Sources for the first-user final fix wave

All pages read on 22 Dec 2026. "Used in" names the module or card that states the claim. Facts marked VM were also run
in the offline probe VMs (Ubuntu 24.04, Debian 12, Rocky 9.9, Fedora 45, Alpine 3.24.4) on the same day.

| Source | Claim it supports | Used in |
|---|---|---|
| https://fedoraproject.org/wiki/Features/tmp-on-tmpfs | `/tmp` is a tmpfs by default on Fedora, since Fedora 18 | 23 Step D4 |
| https://docs.docker.com/engine/install/linux-postinstall/ | the Docker socket belongs to root, other users need `sudo`; the `docker` group "grants root-level privileges to the user" | 26 (docker group note) |
| https://dnf5.readthedocs.io/en/latest/changes_from_dnf4.7.html | dnf5: `history` needs a subcommand (`history list`); `config-manager --set-disabled` is gone, `setopt REPO.enabled=0` replaces it; `repolist -v` is gone, `repoinfo` replaces it (VM) | 11, 19 |
| https://btrfs.readthedocs.io/en/latest/Swapfile.html | a Btrfs swap file must be NODATACOW and preallocated; `btrfs filesystem mkswapfile` (btrfs-progs 6.1 or later) makes one; otherwise `swapon` fails with "Invalid argument" (VM) | 04 |
| https://raw.githubusercontent.com/kubernetes/kubectl/master/pkg/cmd/events/event_printer.go | `kubectl events` prints the object kind unchanged, with its capital (`Deployment/web`) | 31 |
| https://man7.org/linux/man-pages/man7/signal.7.html | SIGQUIT's default action ends the process with a core dump (VM) | 05 |
| https://man7.org/linux/man-pages/man5/proc_pid_exe.5.html | reading `/proc/PID/exe` needs ptrace access; a replaced binary shows " (deleted)" (VM: empty without root) | 19 |
| https://restic.readthedocs.io/en/stable/045_working_with_repos.html | `restic snapshots` lists the snapshots in a repository and asks for its password | restic backup card |
| https://gitlab.isc.org/isc-projects/bind9/-/raw/main/bin/named/server.c | `rndc status` prints the version, the number of zones, the recursive clients and, last, `server is up and running` | rndc card |
| https://gitlab.isc.org/isc-projects/bind9/-/raw/main/bin/rndc/rndc.rst | `rndc status` "displays the status of the server"; the control port is 953 | rndc card |
| https://manpages.debian.org/bookworm/apache2/a2query.1.en.html | `a2query -s` queries sites the way `-c` queries configuration files; without a name `-c` returns all enabled ones | a2ensite card |
| https://manpages.debian.org/bookworm/ca-certificates/update-ca-certificates.8.en.html | certificates with a `.crt` extension under `/usr/local/share/ca-certificates` are trusted | update-ca-certificates card |
| https://raw.githubusercontent.com/kubernetes/kubernetes/master/pkg/printers/internalversion/printers.go | `kubectl get events` prints the object kind in lower case (`printEvent` uses `strings.ToLower`) | 31 |
| https://eff-certbot.readthedocs.io/en/stable/using.html | remove a certificate's references from the web server's configuration before deleting it, or the server may stop working | certbot card |
| https://dnf.readthedocs.io/en/latest/command_ref.html | dnf 4: `repolist --all` lists every known repository, the disabled ones too | dnf card |
| https://dnf5.readthedocs.io/en/latest/commands/repo.8.html | dnf5: `repo list --all` does the same | dnf card |
| https://dnf5.readthedocs.io/en/latest/changes_from_dnf4.7.html | dnf5 dropped `-v`; `repolist` is now `repo list` | dnf card |
