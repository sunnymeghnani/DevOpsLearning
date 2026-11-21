# Command availability probe, package pass for dnf (Rocky Linux, Fedora): which package ships each missing
# command? (labs/vm/probelib.py, labs/vm/vmctl.py probe_system)
# The host copies this file into the throwaway VM after the presence pass and runs
#   sh /tmp/probe_pkg.sh EXTRA_REPO_ID < missing-names
# EXTRA_REPO_ID is the system's extra repository from systems.json ("epel" on Rocky), or empty.
#
# Method (dnf's own query, nothing is installed): `dnf makecache` refreshes the enabled repositories' metadata,
# then ONE `dnf repoquery` asks for every package that owns any of the wanted paths and prints each package's
# name and file list (dnf(8) repoquery "-f <file>, --file <file>": "Limit the resulting set only to the package
# that owns <file>"; dnf5-repoquery(8) "-f, --file=FILE,...": "Limit to packages that own these files"; both
# "--queryformat" with the %{name} and %{files} tags). The extra repository is asked the same way in a second
# repoquery: it is added for that query only (--repofrompath, --repo; dnf(8)), no repository package is
# installed and no configuration is changed. awk then keeps only the listed files that are exactly a wanted
# path: every wanted path is an awk array key compared as a string, never a pattern, so "g++" or "ld.so"
# match only themselves (none of their characters is a glob character either).
# Paths looked up per name (probelib.file_paths): /usr/bin/NAME /bin/NAME /usr/sbin/NAME /sbin/NAME.
#
# Input: one command name per line; only plain names (lower-case letters, digits, . _ + -) are used.
# Output, tab-separated, sorted:
#   K NAME REPO PACKAGE   one per package that ships one of NAME's paths; REPO is "default" (the repositories
#                         enabled on a fresh install) or EXTRA_REPO_ID
#   D done COUNT          last line, only when every query succeeded; COUNT = names looked up
# Exit status 1 (and no D line) when metadata could not be fetched or a query failed: the host records nothing.

set -u
extra=${1:-}
os_release=${PROBE_OS_RELEASE:-/etc/os-release}   # (an override for the unit tests only)
fail() { printf 'probe_pkg_dnf: %s\n' "$*" >&2; exit 1; }

tmp=$(mktemp -d /tmp/probe-pkg.XXXXXX) || fail "mktemp failed"
trap 'rm -rf "$tmp"' EXIT
LC_ALL=C grep -E '^[a-z0-9][a-z0-9._+-]*$' > "$tmp/names"
count=$(awk 'END { print NR }' "$tmp/names")
if [ "$count" -eq 0 ]; then
  printf 'D\tdone\t0\n'
  exit 0
fi

case $extra in
  "") ;;
  epel)   # EPEL's own primary site for this release and architecture (the URL epel-release configures as baseurl)
    major=$(sed -n 's/^VERSION_ID=//p' "$os_release" | tr -d '"' | cut -d. -f1)
    case $major in *[!0-9]*|"") fail "cannot read the release from $os_release" ;; esac
    extra_url="https://dl.fedoraproject.org/pub/epel/$major/Everything/$(uname -m)/" ;;
  *) fail "unknown extra repository '$extra'" ;;
esac

# the wanted paths, one per line; dnf5 takes them as one comma-separated --file list, dnf 4 as --file arguments
awk '{ print "/usr/bin/" $0; print "/bin/" $0; print "/usr/sbin/" $0; print "/sbin/" $0 }' "$tmp/names" > "$tmp/paths"
if dnf --version 2>/dev/null | head -n 1 | grep -q '^dnf5'; then
  set -- "--file=$(paste -s -d, "$tmp/paths")"
else
  set -- --file $(cat "$tmp/paths")        # the paths hold no spaces or glob characters (plain names only)
fi

sudo -n dnf -q -y makecache >&2 || fail "dnf makecache failed"

query() {   # query REPO [dnf options...] -- prints K lines for that repository
  repo=$1
  shift
  sudo -n dnf -q repoquery "$@" --qf '%{name}\n%{files}\n' > "$tmp/answer" || fail "dnf repoquery failed ($repo)"
  awk -v repo="$repo" '
    FNR == NR { w["/usr/bin/" $0] = $0; w["/bin/" $0] = $0; w["/usr/sbin/" $0] = $0; w["/sbin/" $0] = $0; next }
    $0 == "" { next }
    substr($0, 1, 1) != "/" { pkg = $0; next }
    ($0 in w) && pkg != "" { print "K\t" w[$0] "\t" repo "\t" pkg }' "$tmp/names" "$tmp/answer" >> "$tmp/out" ||
    fail "reading the answer failed ($repo)"
}

: > "$tmp/out"
query default "$@"
if [ -n "$extra" ]; then
  query "$extra" "--repofrompath=$extra,$extra_url" "--repo=$extra" "$@"
fi
LC_ALL=C sort -u "$tmp/out" || fail "sort failed"
printf 'D\tdone\t%s\n' "$count"
