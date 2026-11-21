# Command availability probe, package pass for apt (Debian, Ubuntu): which package ships each missing
# command? (labs/vm/probelib.py, labs/vm/vmctl.py probe_system)
# The host copies this file into the throwaway VM after the presence pass and runs
#   sh /tmp/probe_pkg.sh EXTRA_REPO_ID < missing-names
# EXTRA_REPO_ID is the system's extra repository from systems.json, or empty. For apt it names an archive
# component that a fresh install does not enable ("contrib" on Debian 12); Ubuntu passes none.
#
# Method (apt's own tools, nothing is installed): `apt-get update` with two extra index targets asks APT to
# download the archive's Contents files, the per-suite lists of every file in every package
# (/usr/share/doc/apt/acquire-additional-files.md: Acquire::IndexTargets; the same targets apt-file uses).
# `apt-get indextargets` names the downloaded files and `apt-helper cat-file` decompresses them
# (apt-get(8) "indextargets"). One awk process per Contents file then looks up every name at once.
# Lookups are literal: each wanted path is an awk array key compared with the Contents line's path as a
# string, never used as a pattern, so "g++" or "ld.so" match only themselves.
# The extra component is asked the same way in a second, separate apt configuration that exists only in the
# temporary directory: a sources list naming the same archives and suites as the default configuration's deb
# entries (from `apt-get indextargets`), with that component only; an empty sources.list.d; its own lists
# directory; no package cache (Dir::Etc::sourcelist, Dir::Etc::sourceparts, Dir::State::lists,
# Dir::Cache::pkgcache and srcpkgcache "": apt.conf(5)). The guest's /etc/apt, /var/lib/apt/lists and caches
# are not changed by it, and no repository package is installed. Its archives are checked with the keys in
# /etc/apt/trusted.gpg.d, as for any entry without Signed-By.
# Paths looked up per name (probelib.file_paths): /usr/bin/NAME /bin/NAME /usr/sbin/NAME /sbin/NAME.
#
# Input: one command name per line; only plain names (lower-case letters, digits, . _ + -) are used.
# Output, tab-separated, sorted:
#   K NAME REPO PACKAGE       one per package that ships one of NAME's paths; REPO is "default" (the
#                             repositories configured on a fresh install) or EXTRA_REPO_ID (that component)
#   D done COUNT              last line, only when every Contents file was read; COUNT = names looked up
# Exit status 1 (and no D line) when the index could not be refreshed or read: the host records nothing.

set -u
extra=${1:-}
apt_helper=${PROBE_APT_HELPER:-/usr/lib/apt/apt-helper}   # (an override for the unit tests only)
fail() { printf 'probe_pkg_apt: %s\n' "$*" >&2; exit 1; }
case $extra in
  "") ;;
  [a-z0-9]*) case $extra in *[!a-z0-9-]*) fail "not a component name: '$extra'" ;; esac ;;
  *) fail "not a component name: '$extra'" ;;
esac

tmp=$(mktemp -d /tmp/probe-pkg.XXXXXX) || fail "mktemp failed"
# the extra component's lists are written by root (and partial/ is apt's _apt user's): removed as root
trap '[ ! -d "$tmp/extra" ] || sudo -n rm -rf "$tmp/extra"; rm -rf "$tmp"' EXIT
LC_ALL=C grep -E '^[a-z0-9][a-z0-9._+-]*$' > "$tmp/names"
count=$(awk 'END { print NR }' "$tmp/names")
if [ "$count" -eq 0 ]; then
  printf 'D\tdone\t0\n'
  exit 0
fi

# Contents-probe: Debian's per-component Contents files; Contents-probe-suite: Ubuntu's per-suite ones,
# used where an archive has no per-component file (Fallback-Of). Kept compressed in /var/lib/apt/lists.
cat > "$tmp/apt.conf" <<'EOF'
Acquire::IndexTargets::deb::Contents-probe {
    MetaKey "$(COMPONENT)/Contents-$(ARCHITECTURE)";
    ShortDescription "Contents-$(ARCHITECTURE)";
    Description "$(RELEASE)/$(COMPONENT) $(ARCHITECTURE) Contents (deb)";
    PDiffs "false";
    KeepCompressed "true";
};
Acquire::IndexTargets::deb::Contents-probe-suite {
    MetaKey "Contents-$(ARCHITECTURE)";
    ShortDescription "Contents-$(ARCHITECTURE)";
    Description "$(RELEASE) $(ARCHITECTURE) Contents (deb)";
    PDiffs "false";
    KeepCompressed "true";
    Fallback-Of "Contents-probe";
    Identifier "Contents-probe";
};
EOF

sudo -n apt-get -c "$tmp/apt.conf" -q -o APT::Update::Error-Mode=any update >&2 || fail "apt-get update failed"
files=$(apt-get -c "$tmp/apt.conf" indextargets --format '$(FILENAME)' 'Identifier: Contents-probe') ||
  fail "apt-get indextargets failed"
[ -n "$files" ] || fail "the archive offers no Contents file"

mkfifo "$tmp/contents" || fail "mkfifo failed"
: > "$tmp/out"
lookup() {   # lookup REPO FILE... -- prints K lines for the names whose paths those Contents files list
  repo=$1
  shift
  for f in "$@"; do
    "$apt_helper" cat-file "$f" > "$tmp/contents" &
    reader=$!
    awk -v repo="$repo" '
      FNR == NR { w["usr/bin/" $0] = $0; w["bin/" $0] = $0; w["usr/sbin/" $0] = $0; w["sbin/" $0] = $0; next }
      NF == 2 && ($1 in w) {
        n = split($2, loc, ",")
        for (i = 1; i <= n; i++) { p = loc[i]; sub(/.*\//, "", p); print "K\t" w[$1] "\t" repo "\t" p }
      }' "$tmp/names" "$tmp/contents" >> "$tmp/out" || fail "reading $f failed"
    wait "$reader" || fail "cannot decompress $f"
  done
}
lookup default $files

if [ -n "$extra" ]; then
  x=$tmp/extra
  repos=$(apt-get -c "$tmp/apt.conf" indextargets --format '$(REPO_URI) $(RELEASE)' 'Created-By: Packages') ||
    fail "apt-get indextargets failed (the configured archives)"
  mkdir "$x" "$x/parts" "$x/lists" || fail "mkdir failed"
  chmod 755 "$tmp" "$x" "$x/lists"             # apt downloads as _apt into lists/partial
  printf '%s\n' "$repos" | LC_ALL=C sort -u | awk -v c="$extra" 'NF == 2 { print "deb " $1 " " $2 " " c }' \
    > "$x/sources.list" || fail "writing the sources list failed"
  [ -s "$x/sources.list" ] || fail "no configured archive to ask for component '$extra'"
  { cat "$tmp/apt.conf"
    printf 'Dir::Etc::sourcelist "%s";\n' "$x/sources.list"
    printf 'Dir::Etc::sourceparts "%s";\n' "$x/parts"
    printf 'Dir::State::lists "%s";\n' "$x/lists"
    printf 'Dir::Cache::pkgcache "";\nDir::Cache::srcpkgcache "";\n'
  } > "$tmp/extra.conf" || fail "writing the extra configuration failed"
  sudo -n apt-get -c "$tmp/extra.conf" -q -o APT::Update::Error-Mode=any update >&2 ||
    fail "apt-get update failed (component '$extra')"
  xfiles=$(apt-get -c "$tmp/extra.conf" indextargets --format '$(FILENAME)' 'Identifier: Contents-probe') ||
    fail "apt-get indextargets failed (component '$extra')"
  [ -n "$xfiles" ] || fail "the archive offers no Contents file for component '$extra'"
  lookup "$extra" $xfiles
fi
LC_ALL=C sort -u "$tmp/out" || fail "sort failed"
printf 'D\tdone\t%s\n' "$count"
