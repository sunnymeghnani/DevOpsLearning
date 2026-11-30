# Works-everywhere alternatives, guest side: does each alternative run here, offline, as a user without root?
# (labs/vm/vmctl.py prove_system, labs/vm/probelib.py parse_alt_results)
# The host copies this file and the commands (one per line) into the throwaway VM, boots it offline
# (QEMU restrict=on) and runs, as the image's default user:
#   sudo -n sh /tmp/probe_alt_guest.sh DEFAULT_USER TIMEOUT < /tmp/probe_alts     (doas -n where there is no sudo)
# The default user has passwordless sudo or doas, so running the commands as that user would not prove that
# they work without root. With root rights, this script creates a separate user, probealt, with a home and
# the default user's login shell and no sudo or doas rights, and checks that: `sudo -n true` and
# `doas -n true` must both fail for it, and its login environment must start in its home and print nothing.
# Then each command runs in its own login shell of that user (su -l: the user's login PATH and profile),
# from its home, with stdin from /dev/null and at most TIMEOUT seconds (`timeout` where the guest has it,
# otherwise a watchdog that kills it). The command text reaches su as one argument; nothing re-parses it.
# A control `true` runs the same way before and after the commands and must exit 0 with nothing on stdout.
# After each command every process of probealt is killed (except its systemd user manager), so nothing a
# command started outlives it. POSIX sh only: it runs under dash, bash and BusyBox ash.
#
# Output, tab-separated:
#   S user|shell|groups|path|timeout|id|version_id VALUE   facts, first (groups: id -Gn of probealt; path: its
#                                  login PATH; timeout: "timeout" or "fallback"; id, version_id: /etc/os-release)
#   A INDEX ok 0                   command INDEX (1 = first line) exited 0 and printed at least one byte
#   A INDEX fail EXIT FIRST_LINE   anything else: its exit status and the first line of its stderr (control
#                                  characters removed, at most 200 characters), "no output on stdout" when it
#                                  exited 0 silently; EXIT "timeout" when it ran past TIMEOUT
#   D done COUNT                   last line, after the last command
#   E REASON                       the system cannot be proven (exit status 1, no D line)

set -u
user=probealt
def=${1:-}
limit=${2:-}
err() { printf 'E\t%s\n' "$*"; exit 1; }

case $def in ''|*[!a-z0-9_-]*) err "the default user name '$def' is not a plain login name" ;; esac
case $limit in ''|*[!0-9]*|0) err "the timeout '$limit' is not a positive number of seconds" ;; esac
[ "$(id -u)" = 0 ] || err "not started with root rights"

unq="s/^[\"']//; s/[\"']\$//"
printf 'S\tid\t%s\n' "$(sed -n 's/^ID=//p' /etc/os-release 2>/dev/null | sed "$unq")"
printf 'S\tversion_id\t%s\n' "$(sed -n 's/^VERSION_ID=//p' /etc/os-release 2>/dev/null | sed "$unq")"

line=$(getent passwd "$def") || err "the default user $def has no passwd entry"
IFS=: read -r _ _ _ _ _ _ shell <<EOF
$line
EOF
[ -n "$shell" ] || err "the default user $def has no login shell"

if ! getent passwd "$user" >/dev/null 2>&1; then
  if command -v useradd >/dev/null 2>&1; then
    useradd -m -s "$shell" "$user" >&2 || err "useradd $user failed"
  else
    adduser -D -s "$shell" "$user" >&2 || err "adduser $user failed"      # BusyBox
  fi
fi
line=$(getent passwd "$user") || err "the new user $user has no passwd entry"
IFS=: read -r _ _ uid _ _ home ushell <<EOF
$line
EOF
case $uid in ''|*[!0-9]*|0) err "the new user $user has uid '$uid'" ;; esac
[ "$ushell" = "$shell" ] || err "the new user $user has the login shell '$ushell', not $shell"
printf 'S\tuser\t%s\n' "$user"
printf 'S\tshell\t%s\n' "$shell"
printf 'S\tgroups\t%s\n' "$(id -Gn "$user" 2>&1 | tr -d '\000-\037\177')"

# every process of the user, except its systemd user manager (started by pam_systemd for su -l sessions)
kill_user() {
  for st in /proc/[0-9]*/status; do
    p=${st#/proc/}
    p=${p%/status}
    owner=
    while IFS= read -r l; do
      case $l in Uid:*) set -- $l; owner=$2; break ;; esac
    done 2>/dev/null < "$st"
    [ "$owner" = "$uid" ] || continue
    comm=
    IFS= read -r comm 2>/dev/null < "/proc/$p/comm"
    case $comm in systemd|'(sd-pam)') continue ;; esac
    kill -KILL "$p" 2>/dev/null
  done
}

here=$(su -l -c pwd "$user" </dev/null 2>/dev/null)
[ "$here" = "$home" ] || err "the login environment of $user does not start in $home with nothing else on stdout" \
  "(it printed: $(printf '%s' "$here" | head -n 1 | tr -d '\000-\037\177' | cut -c 1-120))"
printf 'S\tpath\t%s\n' "$(su -l -c 'printf %s "$PATH"' "$user" </dev/null 2>/dev/null | tr -d '\000-\037\177')"
for tool in sudo doas; do
  if su -l -c "$tool -n true" "$user" </dev/null >/dev/null 2>&1; then
    kill_user
    err "$tool -n true succeeds for $user: it is not unprivileged"
  fi
done
kill_user

dir=$(mktemp -d /tmp/probe-alt.XXXXXX) || err "mktemp failed"
trap 'rm -rf "$dir"' EXIT
if command -v timeout >/dev/null 2>&1; then how=timeout; else how=fallback; fi
printf 'S\ttimeout\t%s\n' "$how"

# run_one COMMAND: one login shell of the user, stdin /dev/null, stdout and stderr to $dir/out and $dir/err, at most
# $limit seconds; sets rc (its exit status) and late (1 when it ran past the limit). Every process of the user is
# killed afterwards.
run_one() {
  rm -f "$dir/out" "$dir/err" "$dir/late"
  late=
  if [ "$how" = timeout ]; then
    start=$(date +%s)
    timeout -s KILL "$limit" su -l -c "$1" "$user" </dev/null >"$dir/out" 2>"$dir/err"
    rc=$?
    [ "$rc" -ne 0 ] && [ $(($(date +%s) - start)) -ge "$limit" ] && late=1
  else
    su -l -c "$1" "$user" </dev/null >"$dir/out" 2>"$dir/err" &
    pid=$!
    ( sleep "$limit"; : > "$dir/late"; kill -KILL "$pid"; kill_user ) >/dev/null 2>&1 &
    dog=$!
    wait "$pid"
    rc=$?
    kill -KILL "$dog" 2>/dev/null
    wait "$dog" 2>/dev/null
    [ "$rc" -ne 0 ] && [ -f "$dir/late" ] && late=1
  fi
  kill_user
}

# control: `true` through the same path as the commands must exit 0 and print nothing on stdout (a login banner
# or profile output would otherwise make a silent command look "ok"); run before and after the commands
control() {
  run_one true
  if [ -n "$late" ] || [ "$rc" -ne 0 ] || [ -s "$dir/out" ]; then
    err "the control command true, $1 the commands, did not exit 0 silently: exit $rc," \
      "stdout: $(head -n 1 "$dir/out" | tr -d '\000-\037\177' | cut -c 1-120)"
  fi
}

control before
i=0
while IFS= read -r cmd || [ -n "$cmd" ]; do
  i=$((i + 1))
  run_one "$cmd"
  if [ -n "$late" ]; then
    printf 'A\t%s\tfail\ttimeout\ttimeout after %s s\n' "$i" "$limit"
  elif [ "$rc" -eq 0 ] && [ -s "$dir/out" ]; then
    printf 'A\t%s\tok\t0\t\n' "$i"
  else
    first=$(head -n 1 "$dir/err" | tr -d '\000-\037\177' | cut -c 1-200)
    [ -z "$first" ] && [ "$rc" -eq 0 ] && first="no output on stdout"
    printf 'A\t%s\tfail\t%s\t%s\n' "$i" "$rc" "$first"
  fi
done
control after
printf 'D\tdone\t%s\n' "$i"
exit 0
