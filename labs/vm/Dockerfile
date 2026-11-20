# Verify VM runner: QEMU/KVM in a container, so a throwaway Ubuntu 24.04 VM can run the handbook's
# commands and lab rooms without installing anything on the host (labs/vm/README.md).
#
#   python3 labs/vm/vmctl.py check        builds this image (devops-handbook-vm:local) if needed
#
# vmctl.py starts it ONLY as: docker run --device /dev/kvm --cap-drop ALL --security-opt no-new-privileges
# --read-only, no published ports, the named volume devops-handbook-vm on /vm. QEMU's user-mode network
# forwards the guest's SSH to 127.0.0.1 INSIDE this container; vmctl reaches it with `docker exec ... ssh`.
# The first step is a no-op `RUN : devops-handbook-vm`: its build-cache record is unique to this Dockerfile,
# so docker/janitor/janitor.py can tell this project's cache from other projects'.
FROM ubuntu:24.04 AS devops-handbook-vm
RUN : devops-handbook-vm
LABEL devops-handbook.project="vm" org.opencontainers.image.title="devops-handbook-vm"
ENV DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8
# qemu-system-x86 + qemu-utils: the VM and qcow2 overlays; genisoimage: the cloud-init NoCloud seed;
# gpgv + ubuntu-keyring: verify SHA256SUMS.gpg against ubuntu-cloudimage-keyring.gpg before the image is used
RUN apt-get update \
 && apt-get install -y --no-install-recommends qemu-system-x86 qemu-utils genisoimage openssh-client \
      gpgv ubuntu-keyring ca-certificates curl python3 \
 && apt-get clean && rm -rf /var/lib/apt/lists/* \
 && test -s /usr/share/keyrings/ubuntu-cloudimage-keyring.gpg
# Probe (labs/vm/systems.json): publisher keys with no package in ubuntu:24.04, fetched over HTTPS from the
# publisher's own domain. Each keyring holds exactly the one key whose full fingerprint the publisher
# documents; any other key, or none, fails the build.
#   Rocky Linux 9 "Release key 2022": 21CB256AE16FC54C6E652949702D426D350D275D
#     https://rockylinux.org/resources/gpg-key-info (key: https://dl.rockylinux.org/pub/rocky/RPM-GPG-KEY-Rocky-9)
#   Fedora 45: 4F50A6114CD5C6976A7F1179655A4B02F577861E
#     https://fedoraproject.org/security (keys: https://fedoraproject.org/fedora.gpg)
#   Alpine cloud images: F26ADFADBAE702EF7AF637459DA7EF23BFFCDF22
#     https://alpinelinux.org/cloud/ (key: https://alpinelinux.org/keys/tomalok.asc)
RUN apt-get update \
 && apt-get install -y --no-install-recommends gpg \
 && apt-get clean && rm -rf /var/lib/apt/lists/* \
 && set -eu && k=/usr/local/share/devops-handbook-vm/keyrings && mkdir -p "$k" \
 && key() { \
      GNUPGHOME=$(mktemp -d) && export GNUPGHOME \
      && curl -fsSL --proto =https --tlsv1.2 -o "$GNUPGHOME/in" "$1" \
      && gpg --batch --quiet --no-autostart --import "$GNUPGHOME/in" \
      && gpg --batch --no-autostart --export "$2" > "$k/$3" \
      && got=$(gpg --batch --with-colons --show-keys "$k/$3" | awk -F: '$1=="pub"{p=1;next} $1=="fpr"&&p{print $10;p=0}') \
      && if [ "$got" != "$2" ]; then echo "key $3: fingerprint '$got' != '$2'" >&2; exit 1; fi \
      && rm -rf "$GNUPGHOME"; } \
 && key https://dl.rockylinux.org/pub/rocky/RPM-GPG-KEY-Rocky-9 21CB256AE16FC54C6E652949702D426D350D275D rocky-9.gpg \
 && key https://fedoraproject.org/fedora.gpg 4F50A6114CD5C6976A7F1179655A4B02F577861E fedora-45.gpg \
 && key https://alpinelinux.org/keys/tomalok.asc F26ADFADBAE702EF7AF637459DA7EF23BFFCDF22 alpine-cloud.gpg
WORKDIR /vm
CMD ["sleep", "infinity"]
