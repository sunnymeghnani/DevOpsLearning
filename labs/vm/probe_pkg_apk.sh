# Command availability probe, package pass for apk (Alpine): which package ships each missing command?
# (labs/vm/probelib.py, labs/vm/vmctl.py probe_system)
# The host copies this file into the throwaway VM after the presence pass and runs
#   sh /tmp/probe_pkg.sh EXTRA_REPO_ID < missing-names
# EXTRA_REPO_ID is empty: Alpine's cloud image enables both main and community (/etc/apk/repositories), so
# there is no extra repository to ask (a non-empty one is refused).
#
# Method (apk's own query, nothing is installed): `apk update` refreshes the repository indexes, then ONE
# `apk query` asks which packages provide "cmd:NAME" for every name at once (apk-query(8): --match provides,
# --fields name,provides, --all-matches, --format yaml). Alpine's abuild gives every package a "cmd:NAME"
# provide for each executable it installs in bin/, sbin/, usr/bin/ or usr/sbin/: the same four places as
# probelib.file_paths(NAME). apk matches its arguments as globs, so awk keeps only the provides whose command
# part is exactly a wanted name: every name is an awk array key compared as a string, never a pattern, so
# "g++" or "ld.so" match only themselves (and plain names hold no glob character).
#
# Input: one command name per line; only plain names (lower-case letters, digits, . _ + -) are used.
# Output, tab-separated, sorted:
#   K NAME default PACKAGE    one per package of the enabled repositories that provides cmd:NAME
#   D done COUNT              last line, only when the index was refreshed and read; COUNT = names looked up
# Exit status 1 (and no D line) when the index could not be refreshed or queried: the host records nothing.

set -u
extra=${1:-}
fail() { printf 'probe_pkg_apk: %s\n' "$*" >&2; exit 1; }
[ -z "$extra" ] || fail "no extra repository is known for apk systems (got '$extra')"

tmp=$(mktemp -d /tmp/probe-pkg.XXXXXX) || fail "mktemp failed"
trap 'rm -rf "$tmp"' EXIT
LC_ALL=C grep -E '^[a-z0-9][a-z0-9._+-]*$' > "$tmp/names"
count=$(awk 'END { print NR }' "$tmp/names")
if [ "$count" -eq 0 ]; then
  printf 'D\tdone\t0\n'
  exit 0
fi

doas -n apk update -q >&2 || fail "apk update failed"
set --
while IFS= read -r name; do
  set -- "$@" "cmd:$name"
done < "$tmp/names"
apk query --all-matches --match provides --fields name,provides --format yaml "$@" > "$tmp/answer" ||
  fail "apk query failed"
# the YAML lists "- name: PACKAGE" and, under "provides:", one "- cmd:NAME=VERSION" item per provide
awk '
  FNR == NR { w[$0] = 1; next }
  $1 == "-" && $2 == "name:" { pkg = $3; next }
  $1 == "-" && substr($2, 1, 4) == "cmd:" {
    c = substr($2, 5)
    sub(/=.*/, "", c)
    if ((c in w) && pkg != "") print "K\t" c "\tdefault\t" pkg
  }' "$tmp/names" "$tmp/answer" > "$tmp/out" || fail "reading the answer failed"
LC_ALL=C sort -u "$tmp/out" || fail "sort failed"
printf 'D\tdone\t%s\n' "$count"
