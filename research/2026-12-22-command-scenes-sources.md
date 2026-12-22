# Command scenes: sources for the fact review

A review of the 16 scenes on 22 December 2026 listed 21 points. Each was checked again against the card and the page below; pages read the same day.

| Point | Card or scene | Source |
|---|---|---|
| nginx on Debian: `KillMode=mixed`, `TimeoutStopSec=5`, SIGQUIT first | systemctl | the unit file in Debian 13's package `nginx-common`, read from the package (<https://packages.debian.org/trixie/nginx-common>); apache2 `KillMode=mixed`: the handbook's own lab output in `27-learn-linux.md` |
| `control-group` sends SIGTERM to all remaining processes, `mixed` only to the main one | systemctl | <https://www.freedesktop.org/software/systemd/man/latest/systemd.kill.html> |
| 45 s stop timeout on Fedora since 38 | systemctl | <https://fedoraproject.org/wiki/Changes/Shorter_Shutdown_Timer> |
| the `-w` times all count from the start | curl | <https://curl.se/docs/manpage.html> |
| curl checks the certificate against the local CA store | curl | <https://curl.se/docs/sslcerts.html> |
| `undo` to revision 2 gives the Deployment revision 4 | kubectl rollout | <https://kubernetes.io/docs/concepts/workloads/controllers/deployment/> |
| a second `undo` returns to the bad revision 3 | kubectl rollout | follows from the documented revision numbers above; **not lab-tested** |
| `flush-caches` empties the caches the service keeps locally | dig, resolvectl | <https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html>, <https://man7.org/linux/man-pages/man1/resolvectl.1.html> |
| exit code 128 + N only when the signal ends the process | kill | <https://man7.org/linux/man-pages/man1/bash.1.html> |
| "Operation not permitted" for another user's process | kill | <https://man7.org/linux/man-pages/man2/kill.2.html> (EPERM) |
| a `-R` port listens on the server's loopback only, unless `GatewayPorts` allows more | ssh | <https://man.openbsd.org/ssh.1> |
| the kernel completes the handshake before the program accepts | nc | <https://man7.org/linux/man-pages/man2/listen.2.html> |

The other points (mtr, tracepath, ping, openssl, nft, ufw, nc step 2, dig step 1) follow from the text of the card itself.
