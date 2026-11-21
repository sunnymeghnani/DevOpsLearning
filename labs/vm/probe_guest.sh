# Command availability probe, guest side: is each command here on a fresh install? (labs/vm/probelib.py)
# The host copies this file into the throwaway VM and runs it through an interactive login shell:
#   exec "$SHELL" -il /tmp/probe_guest.sh < names
# so the login shell's own PATH, builtins and aliases apply, as for a person who logs in over SSH
# (a non-interactive bash does not report aliases). POSIX sh only: it must give the same answers
# under bash, dash and BusyBox ash (Alpine). Read-only: it writes no file, uses no network and runs
# nothing but the "command -v" builtin, readlink and sed.
#
# Input: one command name per line (empty lines are ignored). Output, tab-separated:
#   S shell|path|os|id|version_id VALUE   facts about the running shell and system, first
#                             (id and version_id: /etc/os-release ID and VERSION_ID, quotes removed)
#   P NAME CODE               one per name; CODE is
#     bb       a path whose fully resolved target is named "busybox"
#     y        any other path
#     sh       a builtin, keyword, alias or shell routine (output that is not a path); an alias only
#              when no program of that name is on PATH (Fedora aliases ls, grep, which: those stay programs)
#     root     found only when PATH is extended with PROBE_ROOT_PATH (default /usr/local/sbin:/usr/sbin:/sbin)
#     missing  not found either way
# Names are only ever used quoted, never as a pattern, so "g++" or "ld.so" are looked up literally.

root_path=${PROBE_ROOT_PATH:-/usr/local/sbin:/usr/sbin:/sbin}

shell_exe=$(readlink "/proc/$$/exe" 2>/dev/null)
[ -n "$shell_exe" ] || shell_exe=${SHELL:-unknown}   # no readlink or no /proc: the login shell's name
# /etc/os-release fields without their quotes (no shell function: it would answer "command -v" for its name)
unq="s/^[\"']//; s/[\"']\$//"
printf 'S\tshell\t%s\n' "${shell_exe##*/}"
printf 'S\tpath\t%s\n' "$PATH"
printf 'S\tos\t%s\n' "$(sed -n 's/^PRETTY_NAME=//p' /etc/os-release 2>/dev/null | sed "$unq")"
printf 'S\tid\t%s\n' "$(sed -n 's/^ID=//p' /etc/os-release 2>/dev/null | sed "$unq")"
printf 'S\tversion_id\t%s\n' "$(sed -n 's/^VERSION_ID=//p' /etc/os-release 2>/dev/null | sed "$unq")"

while IFS= read -r name || [ -n "$name" ]; do
  [ -n "$name" ] || continue
  case $name in
    */*) printf 'P\t%s\tmissing\n' "$name"; continue ;;   # a path, not a command name
  esac
  found=$(command -v -- "$name" 2>/dev/null)
  code=
  case $found in
    "alias "*)                    # an alias may stand for a real program: walk PATH for an executable file
      found=
      rest=$PATH
      while [ -n "$rest" ]; do
        dir=${rest%%:*}
        case $rest in *:*) rest=${rest#*:} ;; *) rest= ;; esac
        if [ -n "$dir" ] && [ -f "$dir/$name" ] && [ -x "$dir/$name" ]; then
          found=$dir/$name
          break
        fi
      done
      [ -n "$found" ] || code=sh ;;
  esac
  [ -z "$code" ] && case $found in
    /*)
      target=$(readlink -f "$found" 2>/dev/null)
      if [ "${target##*/}" = busybox ]; then code=bb; else code=y; fi ;;
    ?*) code=sh ;;
    *)
      found=$(PATH="$PATH:$root_path"; command -v -- "$name" 2>/dev/null)
      case $found in
        /*) code=root ;;
        *) code=missing ;;
      esac ;;
  esac
  printf 'P\t%s\t%s\n' "$name" "$code"
done
exit 0
