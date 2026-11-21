# Command availability report, 2026-11-21

| System | Image | Check | Shell | Date |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 LTS | ubuntu-24.04-server-cloudimg-amd64.img | gpg-detached | bash | 2026-11-21 |
| Debian 12 (bookworm) | debian-12-genericcloud-amd64-20261117-2665.qcow2 | https-sums | bash | 2026-11-21 |
| Rocky Linux 9.9 | Rocky-9-GenericCloud-Base-9.9-20261112.0.x86_64.qcow2 | gpg-detached | bash | 2026-11-21 |
| Fedora 45 Cloud | Fedora-Cloud-Base-Generic-45-1.4.x86_64.qcow2 | gpg-clearsign | bash | 2026-11-21 |
| Alpine Linux 3.24.4 | alpine-3.24.4-x86_64-tiny-r0.qcow2 | gpg-image | busybox | 2026-11-21 |
| Ubuntu 26.04 LTS | ubuntu-26.04-server-cloudimg-amd64.img | gpg-detached | bash | 2026-11-21 |

## Totals

| System | present | needs install | extra repository | bash builtin | vendor or other | not packaged | not probed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ubuntu 24.04 LTS | 317 | 183 | 0 | 0 | 39 | 27 | 0 |
| Debian 12 (bookworm) | 262 | 237 | 0 | 0 | 39 | 28 | 0 |
| Rocky Linux 9.9 | 276 | 131 | 50 | 0 | 43 | 66 | 0 |
| Fedora 45 Cloud | 268 | 196 | 0 | 0 | 38 | 64 | 0 |
| Alpine Linux 3.24.4 | 184 | 258 | 0 | 5 | 30 | 89 | 0 |
| Ubuntu 26.04 LTS | 318 | 180 | 0 | 0 | 37 | 31 | 0 |

## Not on every system, by module

### `01-storage-disk.md`

- `blkid`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `fdisk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`; `Ubuntu 26.04 LTS` `pkg:fio`
- `fsck`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`; `Ubuntu 26.04 LTS` `y`
- `hdparm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:hdparm`; `Rocky Linux 9.9` `pkg:hdparm`; `Fedora 45 Cloud` `pkg:hdparm`; `Alpine Linux 3.24.4` `pkg:hdparm`; `Ubuntu 26.04 LTS` `y`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iotop`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `pkg:iotop`; `Fedora 45 Cloud` `pkg:iotop-c`; `Alpine Linux 3.24.4` `pkg:iotop`; `Ubuntu 26.04 LTS` `pkg:iotop-c`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `lvdisplay`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `lvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `mdadm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mdadm`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:mdadm`; `Alpine Linux 3.24.4` `pkg:mdadm`; `Ubuntu 26.04 LTS` `y`
- `ncdu`: `Ubuntu 24.04 LTS` `pkg:ncdu`; `Debian 12 (bookworm)` `pkg:ncdu`; `Rocky Linux 9.9` `extra:epel:ncdu`; `Fedora 45 Cloud` `pkg:ncdu`; `Alpine Linux 3.24.4` `pkg:ncdu`; `Ubuntu 26.04 LTS` `pkg:ncdu`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-common`
- `nvme`: `Ubuntu 24.04 LTS` `pkg:nvme-cli`; `Debian 12 (bookworm)` `pkg:nvme-cli`; `Rocky Linux 9.9` `pkg:nvme-cli`; `Fedora 45 Cloud` `pkg:nvme-cli`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `pkg:nvme-cli`
- `parted`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:parted`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:parted`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `pvcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `pvdisplay`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `pvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `resize2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `showmount`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-common`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `tune2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `vgdisplay`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `vgextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `xfs_growfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs-extra`; `Ubuntu 26.04 LTS` `y`
- `xfs_repair`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs`; `Ubuntu 26.04 LTS` `y`

### `02-network.md`

- `arp`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`; `Ubuntu 26.04 LTS` `pkg:firewalld`
- `ifconfig`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `iftop`: `Ubuntu 24.04 LTS` `pkg:iftop`; `Debian 12 (bookworm)` `pkg:iftop`; `Rocky Linux 9.9` `extra:epel:iftop`; `Fedora 45 Cloud` `pkg:iftop`; `Alpine Linux 3.24.4` `pkg:iftop`; `Ubuntu 26.04 LTS` `pkg:iftop`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`; `Ubuntu 26.04 LTS` `pkg:iperf3`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nload`: `Ubuntu 24.04 LTS` `pkg:nload`; `Debian 12 (bookworm)` `pkg:nload`; `Rocky Linux 9.9` `extra:epel:nload`; `Fedora 45 Cloud` `pkg:nload`; `Alpine Linux 3.24.4` `pkg:nload`; `Ubuntu 26.04 LTS` `pkg:nload`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `nmcli`: `Ubuntu 24.04 LTS` `pkg:network-manager`; `Debian 12 (bookworm)` `pkg:network-manager`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:networkmanager-cli`; `Ubuntu 26.04 LTS` `pkg:network-manager`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `telnet`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:inetutils-telnet`; `Rocky Linux 9.9` `pkg:telnet`; `Fedora 45 Cloud` `pkg:telnet`; `Alpine Linux 3.24.4` `pkg:inetutils-telnet`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `traceroute`: `Ubuntu 24.04 LTS` `pkg:traceroute`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:traceroute`; `Fedora 45 Cloud` `pkg:traceroute`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `pkg:traceroute`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`

### `03-cpu-performance.md`

- `htop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:htop`; `Rocky Linux 9.9` `extra:epel:htop`; `Fedora 45 Cloud` `pkg:htop`; `Alpine Linux 3.24.4` `pkg:htop`; `Ubuntu 26.04 LTS` `y`
- `lscpu`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lscpu`; `Ubuntu 26.04 LTS` `y`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `perf`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-perf`; `Rocky Linux 9.9` `pkg:perf`; `Fedora 45 Cloud` `pkg:perf`; `Alpine Linux 3.24.4` `pkg:perf`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `turbostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-cpupower`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:kernel-tools`; `Alpine Linux 3.24.4` `pkg:cpupower`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`

### `04-memory.md`

- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `numactl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`; `Ubuntu 26.04 LTS` `y`
- `numastat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `slabtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `smem`: `Ubuntu 24.04 LTS` `pkg:smem`; `Debian 12 (bookworm)` `pkg:smem`; `Rocky Linux 9.9` `extra:epel:smem`; `Fedora 45 Cloud` `pkg:smem`; `Alpine Linux 3.24.4` `pkg:cfitsio`; `Ubuntu 26.04 LTS` `pkg:smem`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`

### `05-processes.md`

- `disown`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`; `Ubuntu 26.04 LTS` `sh`
- `gdb`: `Ubuntu 24.04 LTS` `pkg:gdb`; `Debian 12 (bookworm)` `pkg:gdb`; `Rocky Linux 9.9` `pkg:gdb`; `Fedora 45 Cloud` `pkg:gdb`; `Alpine Linux 3.24.4` `pkg:gdb`; `Ubuntu 26.04 LTS` `pkg:gdb`
- `jstack`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jdk-headless`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `ltrace`: `Ubuntu 24.04 LTS` `pkg:ltrace`; `Debian 12 (bookworm)` `pkg:ltrace`; `Rocky Linux 9.9` `pkg:ltrace`; `Fedora 45 Cloud` `pkg:ltrace`; `Alpine Linux 3.24.4` `pkg:ltrace`; `Ubuntu 26.04 LTS` `pkg:ltrace`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `tmux`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:tmux`; `Rocky Linux 9.9` `pkg:tmux`; `Fedora 45 Cloud` `pkg:tmux`; `Alpine Linux 3.24.4` `pkg:tmux`; `Ubuntu 26.04 LTS` `y`

### `06-logs-journal.md`

- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `logrotate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:logrotate`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:logrotate`; `Ubuntu 26.04 LTS` `y`
- `multitail`: `Ubuntu 24.04 LTS` `pkg:multitail`; `Debian 12 (bookworm)` `pkg:multitail`; `Rocky Linux 9.9` `extra:epel:multitail`; `Fedora 45 Cloud` `pkg:multitail`; `Alpine Linux 3.24.4` `pkg:multitail`; `Ubuntu 26.04 LTS` `pkg:multitail`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`
- `zless`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `07-services-systemd.md`

- `chkconfig`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `pkg:chkconfig`; `Fedora 45 Cloud` `pkg:chkconfig`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `service`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `08-dns.md`

- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `host`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `named-checkconf`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`; `Ubuntu 26.04 LTS` `pkg:bind9-utils`
- `named-checkzone`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `pkg:bind9-utils`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `rndc`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`; `Ubuntu 26.04 LTS` `pkg:bind9-utils`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`

### `09-ssh-remote-access.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `10-users-permissions-security.md`

- `aa-complain`: `Ubuntu 24.04 LTS` `pkg:apparmor-utils`; `Debian 12 (bookworm)` `pkg:apparmor-utils`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`; `Ubuntu 26.04 LTS` `pkg:apparmor-utils`
- `aa-status`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`; `Ubuntu 26.04 LTS` `y`
- `audit2why`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils-python-utils`
- `auditctl`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `aureport`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `chage`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `chcon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `debsums`: `Ubuntu 24.04 LTS` `pkg:debsums`; `Debian 12 (bookworm)` `pkg:debsums`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:debsums`
- `faillock`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:linux-pam`; `Ubuntu 26.04 LTS` `y`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`; `Ubuntu 26.04 LTS` `pkg:selinux-utils`
- `getfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`; `Ubuntu 26.04 LTS` `pkg:acl`
- `getsebool`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`; `Ubuntu 26.04 LTS` `pkg:selinux-utils`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lastb`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-login`; `Ubuntu 26.04 LTS` `-`
- `lastlog`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:shadow-login`; `Ubuntu 26.04 LTS` `-`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `pam_tally2`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `restorecon`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils-python-utils`
- `sestatus`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils`
- `setenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`; `Ubuntu 26.04 LTS` `pkg:selinux-utils`
- `setfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`; `Ubuntu 26.04 LTS` `pkg:acl`
- `setsebool`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `visudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `w`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`

### `11-packages.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-key`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `-`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `checkrestart`: `Ubuntu 24.04 LTS` `pkg:debian-goodies`; `Debian 12 (bookworm)` `pkg:debian-goodies`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:debian-goodies`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `ldconfig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `needs-restarting`: `Ubuntu 24.04 LTS` `pkg:zypper`; `Debian 12 (bookworm)` `pkg:zypper`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:dnf-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:zypper`
- `package-cleanup`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:dnf-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `pip`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`; `Ubuntu 26.04 LTS` `pkg:python3-pip`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `which`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `pkg:which`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `12-time-ntp.md`

- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `chronyd`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `hwclock`: `Ubuntu 24.04 LTS` `pkg:util-linux-extra`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `ntpdate`: `Ubuntu 24.04 LTS` `pkg:ntpsec-ntpdate`; `Debian 12 (bookworm)` `pkg:ntpsec-ntpdate`; `Rocky Linux 9.9` `extra:epel:ntpsec`; `Fedora 45 Cloud` `pkg:ntpsec`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:ntpsec-ntpdate`
- `ntpq`: `Ubuntu 24.04 LTS` `pkg:ntpsec`; `Debian 12 (bookworm)` `pkg:ntpsec`; `Rocky Linux 9.9` `extra:epel:ntpsec`; `Fedora 45 Cloud` `pkg:ntpsec`; `Alpine Linux 3.24.4` `pkg:ntpsec`; `Ubuntu 26.04 LTS` `pkg:ntpsec`
- `ntpstat`: `Ubuntu 24.04 LTS` `pkg:ntpstat`; `Debian 12 (bookworm)` `pkg:ntpstat`; `Rocky Linux 9.9` `pkg:ntpstat`; `Fedora 45 Cloud` `pkg:ntpstat`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:ntpstat`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `13-kernel-system.md`

- `coredumpctl`: `Ubuntu 24.04 LTS` `pkg:systemd-coredump`; `Debian 12 (bookworm)` `pkg:systemd-coredump`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:systemd-coredump`
- `dmidecode`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:dmidecode`; `Rocky Linux 9.9` `pkg:dmidecode`; `Fedora 45 Cloud` `pkg:dmidecode`; `Alpine Linux 3.24.4` `pkg:dmidecode`; `Ubuntu 26.04 LTS` `y`
- `grubby`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ipmitool`: `Ubuntu 24.04 LTS` `pkg:ipmitool`; `Debian 12 (bookworm)` `pkg:ipmitool`; `Rocky Linux 9.9` `pkg:ipmitool`; `Fedora 45 Cloud` `pkg:ipmitool`; `Alpine Linux 3.24.4` `pkg:ipmitool`; `Ubuntu 26.04 LTS` `pkg:ipmitool`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `lscpu`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lscpu`; `Ubuntu 26.04 LTS` `y`
- `lshw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lshw`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:lshw`; `Alpine Linux 3.24.4` `pkg:lshw`; `Ubuntu 26.04 LTS` `y`
- `lspci`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:pciutils`; `Fedora 45 Cloud` `pkg:pciutils`; `Alpine Linux 3.24.4` `pkg:pciutils`; `Ubuntu 26.04 LTS` `y`
- `lsusb`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:usbutils`; `Rocky Linux 9.9` `pkg:usbutils`; `Fedora 45 Cloud` `pkg:usbutils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `modinfo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `nvme`: `Ubuntu 24.04 LTS` `pkg:nvme-cli`; `Debian 12 (bookworm)` `pkg:nvme-cli`; `Rocky Linux 9.9` `pkg:nvme-cli`; `Fedora 45 Cloud` `pkg:nvme-cli`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `pkg:nvme-cli`
- `sensors`: `Ubuntu 24.04 LTS` `pkg:lm-sensors`; `Debian 12 (bookworm)` `pkg:lm-sensors`; `Rocky Linux 9.9` `pkg:lm_sensors`; `Fedora 45 Cloud` `pkg:lm_sensors`; `Alpine Linux 3.24.4` `pkg:lm-sensors`; `Ubuntu 26.04 LTS` `pkg:lm-sensors`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-detect-virt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `14-docker-containers.md`

- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `ctr`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd-ctr`; `Ubuntu 26.04 LTS` `pkg:containerd`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `15-kubernetes.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `16-aws-cloud.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `file`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:file`; `Ubuntu 26.04 LTS` `y`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `resize2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `xfs_growfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs-extra`; `Ubuntu 26.04 LTS` `y`

### `17-windows.md`

- `arp`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `shutdown`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `18-web-http-tls.md`

- `ab`: `Ubuntu 24.04 LTS` `pkg:apache2-utils`; `Debian 12 (bookworm)` `pkg:apache2-utils`; `Rocky Linux 9.9` `pkg:httpd-tools`; `Fedora 45 Cloud` `pkg:httpd-tools`; `Alpine Linux 3.24.4` `pkg:apache2-utils`; `Ubuntu 26.04 LTS` `pkg:apache2-utils`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `websocat`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:websocat`; `Ubuntu 26.04 LTS` `-`
- `wrk`: `Ubuntu 24.04 LTS` `pkg:wrk`; `Debian 12 (bookworm)` `pkg:wrk`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:wrk`; `Ubuntu 26.04 LTS` `pkg:wrk`

### `19-cheatsheet.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`; `Ubuntu 26.04 LTS` `pkg:iperf3`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`

### `20-macos.md`

- `htop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:htop`; `Rocky Linux 9.9` `extra:epel:htop`; `Fedora 45 Cloud` `pkg:htop`; `Alpine Linux 3.24.4` `pkg:htop`; `Ubuntu 26.04 LTS` `y`
- `ifconfig`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `ncdu`: `Ubuntu 24.04 LTS` `pkg:ncdu`; `Debian 12 (bookworm)` `pkg:ncdu`; `Rocky Linux 9.9` `extra:epel:ncdu`; `Fedora 45 Cloud` `pkg:ncdu`; `Alpine Linux 3.24.4` `pkg:ncdu`; `Ubuntu 26.04 LTS` `pkg:ncdu`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `traceroute`: `Ubuntu 24.04 LTS` `pkg:traceroute`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:traceroute`; `Fedora 45 Cloud` `pkg:traceroute`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `pkg:traceroute`

### `21-case-apache-443-dokploy.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apache2`: `Ubuntu 24.04 LTS` `pkg:apache2-bin`; `Debian 12 (bookworm)` `pkg:apache2-bin`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2-bin`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `iptables-save`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lsb_release`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:lsb_release`; `Fedora 45 Cloud` `pkg:lsb_release`; `Alpine Linux 3.24.4` `pkg:lsb-release-minimal`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mysqldump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `script`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:util-linux-script`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `22-playbook-ports-inventory.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:arping`
- `auditctl`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `cilium-dbg`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `declare`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`; `Ubuntu 26.04 LTS` `sh`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `getcap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-getcap`; `Ubuntu 26.04 LTS` `y`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `iptables-save`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `ipvsadm`: `Ubuntu 24.04 LTS` `pkg:ipvsadm`; `Debian 12 (bookworm)` `pkg:ipvsadm`; `Rocky Linux 9.9` `pkg:ipvsadm`; `Fedora 45 Cloud` `pkg:ipvsadm`; `Alpine Linux 3.24.4` `pkg:ipvsadm`; `Ubuntu 26.04 LTS` `pkg:ipvsadm`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lsns`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mysql-client-core`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `pm2`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `podman`: `Ubuntu 24.04 LTS` `pkg:podman`; `Debian 12 (bookworm)` `pkg:podman`; `Rocky Linux 9.9` `pkg:podman`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:podman`; `Ubuntu 26.04 LTS` `pkg:podman`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `23-playbook-slow-system.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `atop`: `Ubuntu 24.04 LTS` `pkg:atop`; `Debian 12 (bookworm)` `pkg:atop`; `Rocky Linux 9.9` `extra:epel:atop`; `Fedora 45 Cloud` `pkg:atop`; `Alpine Linux 3.24.4` `pkg:atop`; `Ubuntu 26.04 LTS` `pkg:atop`
- `atopsar`: `Ubuntu 24.04 LTS` `pkg:atop`; `Debian 12 (bookworm)` `pkg:atop`; `Rocky Linux 9.9` `extra:epel:atop`; `Fedora 45 Cloud` `pkg:atop`; `Alpine Linux 3.24.4` `pkg:atop`; `Ubuntu 26.04 LTS` `pkg:atop`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `cpupower`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-cpupower`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:kernel-tools`; `Alpine Linux 3.24.4` `pkg:cpupower`; `Ubuntu 26.04 LTS` `y`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `e4defrag`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `execsnoop-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `exportfs`: `Ubuntu 24.04 LTS` `pkg:nfs-kernel-server`; `Debian 12 (bookworm)` `pkg:nfs-kernel-server`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-kernel-server`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`; `Ubuntu 26.04 LTS` `pkg:fio`
- `htop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:htop`; `Rocky Linux 9.9` `extra:epel:htop`; `Fedora 45 Cloud` `pkg:htop`; `Alpine Linux 3.24.4` `pkg:htop`; `Ubuntu 26.04 LTS` `y`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iotop`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `pkg:iotop`; `Fedora 45 Cloud` `pkg:iotop-c`; `Alpine Linux 3.24.4` `pkg:iotop`; `Ubuntu 26.04 LTS` `pkg:iotop-c`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`; `Ubuntu 26.04 LTS` `pkg:iperf3`
- `ipmitool`: `Ubuntu 24.04 LTS` `pkg:ipmitool`; `Debian 12 (bookworm)` `pkg:ipmitool`; `Rocky Linux 9.9` `pkg:ipmitool`; `Fedora 45 Cloud` `pkg:ipmitool`; `Alpine Linux 3.24.4` `pkg:ipmitool`; `Ubuntu 26.04 LTS` `pkg:ipmitool`
- `jcmd`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jdk-headless`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `jstack`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jdk-headless`
- `jstat`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jdk-headless`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `lslocks`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `ltrace`: `Ubuntu 24.04 LTS` `pkg:ltrace`; `Debian 12 (bookworm)` `pkg:ltrace`; `Rocky Linux 9.9` `pkg:ltrace`; `Fedora 45 Cloud` `pkg:ltrace`; `Alpine Linux 3.24.4` `pkg:ltrace`; `Ubuntu 26.04 LTS` `pkg:ltrace`
- `mdadm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mdadm`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:mdadm`; `Alpine Linux 3.24.4` `pkg:mdadm`; `Ubuntu 26.04 LTS` `y`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mysql-client-core`
- `nano`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:nano`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nano`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-common`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `numactl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`; `Ubuntu 26.04 LTS` `y`
- `numastat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:numactl`; `Rocky Linux 9.9` `pkg:numactl`; `Fedora 45 Cloud` `pkg:numactl`; `Alpine Linux 3.24.4` `pkg:numactl-tools`; `Ubuntu 26.04 LTS` `y`
- `offcputime-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `perf`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-perf`; `Rocky Linux 9.9` `pkg:perf`; `Fedora 45 Cloud` `pkg:perf`; `Alpine Linux 3.24.4` `pkg:perf`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `promtool`: `Ubuntu 24.04 LTS` `pkg:prometheus`; `Debian 12 (bookworm)` `pkg:prometheus`; `Rocky Linux 9.9` `extra:epel:prometheus`; `Fedora 45 Cloud` `pkg:prometheus`; `Alpine Linux 3.24.4` `pkg:prometheus`; `Ubuntu 26.04 LTS` `pkg:promtool`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `run-parts`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:crontabs`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `sensors`: `Ubuntu 24.04 LTS` `pkg:lm-sensors`; `Debian 12 (bookworm)` `pkg:lm-sensors`; `Rocky Linux 9.9` `pkg:lm_sensors`; `Fedora 45 Cloud` `pkg:lm_sensors`; `Alpine Linux 3.24.4` `pkg:lm-sensors`; `Ubuntu 26.04 LTS` `pkg:lm-sensors`
- `slabtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `smem`: `Ubuntu 24.04 LTS` `pkg:smem`; `Debian 12 (bookworm)` `pkg:smem`; `Rocky Linux 9.9` `extra:epel:smem`; `Fedora 45 Cloud` `pkg:smem`; `Alpine Linux 3.24.4` `pkg:cfitsio`; `Ubuntu 26.04 LTS` `pkg:smem`
- `sqlcmd`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `stress-ng`: `Ubuntu 24.04 LTS` `pkg:stress-ng`; `Debian 12 (bookworm)` `pkg:stress-ng`; `Rocky Linux 9.9` `pkg:stress-ng`; `Fedora 45 Cloud` `pkg:stress-ng`; `Alpine Linux 3.24.4` `pkg:stress-ng`; `Ubuntu 26.04 LTS` `pkg:stress-ng`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `turbostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-cpupower`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:kernel-tools`; `Alpine Linux 3.24.4` `pkg:cpupower`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `xfs_db`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs-extra`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `24-playbook-network-speed.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:arping`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`; `Ubuntu 26.04 LTS` `pkg:fio`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`; `Ubuntu 26.04 LTS` `pkg:firewalld`
- `iftop`: `Ubuntu 24.04 LTS` `pkg:iftop`; `Debian 12 (bookworm)` `pkg:iftop`; `Rocky Linux 9.9` `extra:epel:iftop`; `Fedora 45 Cloud` `pkg:iftop`; `Alpine Linux 3.24.4` `pkg:iftop`; `Ubuntu 26.04 LTS` `pkg:iftop`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`; `Ubuntu 26.04 LTS` `pkg:iperf3`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `iw`: `Ubuntu 24.04 LTS` `pkg:iw`; `Debian 12 (bookworm)` `pkg:iw`; `Rocky Linux 9.9` `pkg:iw`; `Fedora 45 Cloud` `pkg:iw`; `Alpine Linux 3.24.4` `pkg:iw`; `Ubuntu 26.04 LTS` `pkg:iw`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lspci`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:pciutils`; `Fedora 45 Cloud` `pkg:pciutils`; `Alpine Linux 3.24.4` `pkg:pciutils`; `Ubuntu 26.04 LTS` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`; `Ubuntu 26.04 LTS` `y`
- `nano`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:nano`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nano`; `Ubuntu 26.04 LTS` `y`
- `nethogs`: `Ubuntu 24.04 LTS` `pkg:nethogs`; `Debian 12 (bookworm)` `pkg:nethogs`; `Rocky Linux 9.9` `extra:epel:nethogs`; `Fedora 45 Cloud` `pkg:nethogs`; `Alpine Linux 3.24.4` `pkg:nethogs`; `Ubuntu 26.04 LTS` `pkg:nethogs`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-common`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nload`: `Ubuntu 24.04 LTS` `pkg:nload`; `Debian 12 (bookworm)` `pkg:nload`; `Rocky Linux 9.9` `extra:epel:nload`; `Fedora 45 Cloud` `pkg:nload`; `Alpine Linux 3.24.4` `pkg:nload`; `Ubuntu 26.04 LTS` `pkg:nload`
- `nmcli`: `Ubuntu 24.04 LTS` `pkg:network-manager`; `Debian 12 (bookworm)` `pkg:network-manager`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:networkmanager-cli`; `Ubuntu 26.04 LTS` `pkg:network-manager`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-detect-virt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vnstat`: `Ubuntu 24.04 LTS` `pkg:vnstat`; `Debian 12 (bookworm)` `pkg:vnstat`; `Rocky Linux 9.9` `extra:epel:vnstat`; `Fedora 45 Cloud` `pkg:vnstat`; `Alpine Linux 3.24.4` `pkg:vnstat`; `Ubuntu 26.04 LTS` `pkg:vnstat`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`; `Ubuntu 26.04 LTS` `pkg:wireguard-tools`

### `25-playbook-site-down.md`

- `a2dismod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`; `Ubuntu 26.04 LTS` `pkg:firewalld`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`; `Ubuntu 26.04 LTS` `y`
- `mysqladmin`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pg_isready`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `php-fpm8.3`: `Ubuntu 24.04 LTS` `pkg:php8.3-fpm`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`; `Ubuntu 26.04 LTS` `pkg:redis-tools`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `script`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:util-linux-script`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`

### `26-playbook-containers-k8s.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `containerd`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd`; `Ubuntu 26.04 LTS` `pkg:containerd`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`; `Ubuntu 26.04 LTS` `pkg:selinux-utils`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `numfmt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:coreutils`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-alternatives`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:dpkg`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `27-learn-linux.md`

- `aa-status`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`; `Ubuntu 26.04 LTS` `y`
- `adduser`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `atq`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`; `Ubuntu 26.04 LTS` `pkg:at`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `blkid`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `chage`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `fdisk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `file`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:file`; `Ubuntu 26.04 LTS` `y`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`; `Ubuntu 26.04 LTS` `pkg:selinux-utils`
- `getfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`; `Ubuntu 26.04 LTS` `pkg:acl`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `groupadd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`; `Ubuntu 26.04 LTS` `y`
- `logrotate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:logrotate`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:logrotate`; `Ubuntu 26.04 LTS` `y`
- `losetup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `lsinitramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `lsns`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `lvcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `lvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `man`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:man-db`; `Ubuntu 26.04 LTS` `y`
- `mapfile`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`; `Ubuntu 26.04 LTS` `sh`
- `mkfs.ext4`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `modinfo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `multipass`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `numfmt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:coreutils`; `Ubuntu 26.04 LTS` `y`
- `parted`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:parted`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:parted`; `Ubuntu 26.04 LTS` `y`
- `pvcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `pvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `restorecon`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils`
- `rpm`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `run-parts`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:crontabs`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils-python-utils`
- `setfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`; `Ubuntu 26.04 LTS` `pkg:acl`
- `shellcheck`: `Ubuntu 24.04 LTS` `pkg:shellcheck`; `Debian 12 (bookworm)` `pkg:shellcheck`; `Rocky Linux 9.9` `extra:epel:ShellCheck`; `Fedora 45 Cloud` `pkg:ShellCheck`; `Alpine Linux 3.24.4` `pkg:shellcheck`; `Ubuntu 26.04 LTS` `pkg:shellcheck`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-cgls`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-delta`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `taskset`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `tune2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `unattended-upgrade`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `vgcreate`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `vgextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `visudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `28-learn-networking.md`

- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:arping`
- `bridge`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `dnf`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`; `Ubuntu 26.04 LTS` `pkg:firewalld`
- `ipcalc`: `Ubuntu 24.04 LTS` `pkg:ipcalc`; `Debian 12 (bookworm)` `pkg:ipcalc`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ipcalc`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:ipcalc`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`; `Ubuntu 26.04 LTS` `pkg:iperf3`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mtr`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mtr`; `Rocky Linux 9.9` `pkg:mtr`; `Fedora 45 Cloud` `pkg:mtr`; `Alpine Linux 3.24.4` `pkg:mtr`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `netstat`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `tshark`: `Ubuntu 24.04 LTS` `pkg:tshark`; `Debian 12 (bookworm)` `pkg:tshark`; `Rocky Linux 9.9` `pkg:wireshark-cli`; `Fedora 45 Cloud` `pkg:wireshark-cli`; `Alpine Linux 3.24.4` `pkg:tshark`; `Ubuntu 26.04 LTS` `pkg:tshark`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`; `Ubuntu 26.04 LTS` `pkg:wireguard-tools`

### `29-learn-webservers-proxies.md`

- `a2dismod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2query`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `ab`: `Ubuntu 24.04 LTS` `pkg:apache2-utils`; `Debian 12 (bookworm)` `pkg:apache2-utils`; `Rocky Linux 9.9` `pkg:httpd-tools`; `Fedora 45 Cloud` `pkg:httpd-tools`; `Alpine Linux 3.24.4` `pkg:apache2-utils`; `Ubuntu 26.04 LTS` `pkg:apache2-utils`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `haproxy`: `Ubuntu 24.04 LTS` `pkg:haproxy`; `Debian 12 (bookworm)` `pkg:haproxy`; `Rocky Linux 9.9` `pkg:haproxy`; `Fedora 45 Cloud` `pkg:haproxy`; `Alpine Linux 3.24.4` `pkg:haproxy`; `Ubuntu 26.04 LTS` `pkg:haproxy`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `shopt`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`; `Ubuntu 26.04 LTS` `sh`
- `socat`: `Ubuntu 24.04 LTS` `pkg:socat`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:socat`; `Fedora 45 Cloud` `pkg:socat`; `Alpine Linux 3.24.4` `pkg:socat`; `Ubuntu 26.04 LTS` `pkg:socat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tshark`: `Ubuntu 24.04 LTS` `pkg:tshark`; `Debian 12 (bookworm)` `pkg:tshark`; `Rocky Linux 9.9` `pkg:wireshark-cli`; `Fedora 45 Cloud` `pkg:wireshark-cli`; `Alpine Linux 3.24.4` `pkg:tshark`; `Ubuntu 26.04 LTS` `pkg:tshark`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `30-learn-docker.md`

- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `bridge`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `capsh`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-utils`; `Ubuntu 26.04 LTS` `y`
- `cosign`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:cosign`; `Ubuntu 26.04 LTS` `pkg:cosign`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dockerd-rootless-setuptool.sh`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:moby-engine-rootless-extras`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `file`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:file`; `Ubuntu 26.04 LTS` `y`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`; `Ubuntu 26.04 LTS` `y`
- `lsns`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `machinectl`: `Ubuntu 24.04 LTS` `pkg:systemd-container`; `Debian 12 (bookworm)` `pkg:systemd-container`; `Rocky Linux 9.9` `pkg:systemd-container`; `Fedora 45 Cloud` `pkg:systemd-container`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:systemd-container`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `php`: `Ubuntu 24.04 LTS` `pkg:php8.3-cli`; `Debian 12 (bookworm)` `pkg:php8.2-cli`; `Rocky Linux 9.9` `pkg:php-cli`; `Fedora 45 Cloud` `pkg:php-cli`; `Alpine Linux 3.24.4` `pkg:php85`; `Ubuntu 26.04 LTS` `pkg:php8.5-cli`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-detect-virt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`

### `31-learn-kubernetes.md`

- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `containerd`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd`; `Ubuntu 26.04 LTS` `pkg:containerd`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `ctr`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd-ctr`; `Ubuntu 26.04 LTS` `pkg:containerd`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `etcdctl`: `Ubuntu 24.04 LTS` `pkg:etcd-client`; `Debian 12 (bookworm)` `pkg:etcd-client`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:etcd-ctl`; `Ubuntu 26.04 LTS` `pkg:etcd-client`
- `etcdutl`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:etcd-server`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `gpg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:gpg`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gpg`; `Ubuntu 26.04 LTS` `y`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`; `Ubuntu 26.04 LTS` `vendor`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `iptables-save`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `strings`: `Ubuntu 24.04 LTS` `pkg:binutils`; `Debian 12 (bookworm)` `pkg:binutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:binutils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapoff`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vim`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:vim-enhanced`; `Fedora 45 Cloud` `pkg:vim-enhanced`; `Alpine Linux 3.24.4` `pkg:vim`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `32-learn-performance-observability.md`

- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`; `Ubuntu 26.04 LTS` `pkg:prometheus-alertmanager`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `biolatency-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `biosnoop-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `execsnoop-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `fincore`: `Ubuntu 24.04 LTS` `pkg:util-linux-extra`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `fio`: `Ubuntu 24.04 LTS` `pkg:fio`; `Debian 12 (bookworm)` `pkg:fio`; `Rocky Linux 9.9` `pkg:fio`; `Fedora 45 Cloud` `pkg:fio`; `Alpine Linux 3.24.4` `pkg:fio`; `Ubuntu 26.04 LTS` `pkg:fio`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `hey`: `Ubuntu 24.04 LTS` `pkg:hey`; `Debian 12 (bookworm)` `pkg:hey`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:hey`; `Ubuntu 26.04 LTS` `pkg:hey`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iotop-c`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:iotop-c`
- `iperf3`: `Ubuntu 24.04 LTS` `pkg:iperf3`; `Debian 12 (bookworm)` `pkg:iperf3`; `Rocky Linux 9.9` `pkg:iperf3`; `Fedora 45 Cloud` `pkg:iperf3`; `Alpine Linux 3.24.4` `pkg:iperf3`; `Ubuntu 26.04 LTS` `pkg:iperf3`
- `java`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jre-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jre-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-headless`; `Alpine Linux 3.24.4` `pkg:openjdk21-jre-headless`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jre-headless`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `jstack`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jdk-headless`
- `jstat`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jdk-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jdk-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-devel`; `Fedora 45 Cloud` `pkg:java-25-openjdk-devel`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jdk-headless`
- `k6`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsb_release`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:lsb_release`; `Fedora 45 Cloud` `pkg:lsb_release`; `Alpine Linux 3.24.4` `pkg:lsb-release-minimal`; `Ubuntu 26.04 LTS` `y`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `lscpu`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lscpu`; `Ubuntu 26.04 LTS` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `mpstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mysql-client-core`
- `mysqldumpslow`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql-server`; `Fedora 45 Cloud` `pkg:mysql-server`; `Alpine Linux 3.24.4` `pkg:mariadb-client-perl`; `Ubuntu 26.04 LTS` `pkg:mysql-server-core`
- `nfsstat`: `Ubuntu 24.04 LTS` `pkg:nfs-common`; `Debian 12 (bookworm)` `pkg:nfs-common`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-common-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-common`
- `node`: `Ubuntu 24.04 LTS` `pkg:nodejs`; `Debian 12 (bookworm)` `pkg:nodejs`; `Rocky Linux 9.9` `pkg:nodejs`; `Fedora 45 Cloud` `pkg:nodejs`; `Alpine Linux 3.24.4` `pkg:nodejs`; `Ubuntu 26.04 LTS` `pkg:nodejs`
- `nstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `nvme`: `Ubuntu 24.04 LTS` `pkg:nvme-cli`; `Debian 12 (bookworm)` `pkg:nvme-cli`; `Rocky Linux 9.9` `pkg:nvme-cli`; `Fedora 45 Cloud` `pkg:nvme-cli`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `pkg:nvme-cli`
- `offcputime-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `opentelemetry-bootstrap`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `opentelemetry-instrument`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `perf`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:linux-perf`; `Rocky Linux 9.9` `pkg:perf`; `Fedora 45 Cloud` `pkg:perf`; `Alpine Linux 3.24.4` `pkg:perf`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `pip`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`; `Ubuntu 26.04 LTS` `pkg:python3-pip`
- `promtool`: `Ubuntu 24.04 LTS` `pkg:prometheus`; `Debian 12 (bookworm)` `pkg:prometheus`; `Rocky Linux 9.9` `extra:epel:prometheus`; `Fedora 45 Cloud` `pkg:prometheus`; `Alpine Linux 3.24.4` `pkg:prometheus`; `Ubuntu 26.04 LTS` `pkg:promtool`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `py-spy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `reboot`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `runqlat-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `sar`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `smem`: `Ubuntu 24.04 LTS` `pkg:smem`; `Debian 12 (bookworm)` `pkg:smem`; `Rocky Linux 9.9` `extra:epel:smem`; `Fedora 45 Cloud` `pkg:smem`; `Alpine Linux 3.24.4` `pkg:cfitsio`; `Ubuntu 26.04 LTS` `pkg:smem`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `strace`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:strace`; `Rocky Linux 9.9` `pkg:strace`; `Fedora 45 Cloud` `pkg:strace`; `Alpine Linux 3.24.4` `pkg:strace`; `Ubuntu 26.04 LTS` `y`
- `stress-ng`: `Ubuntu 24.04 LTS` `pkg:stress-ng`; `Debian 12 (bookworm)` `pkg:stress-ng`; `Rocky Linux 9.9` `pkg:stress-ng`; `Fedora 45 Cloud` `pkg:stress-ng`; `Alpine Linux 3.24.4` `pkg:stress-ng`; `Ubuntu 26.04 LTS` `pkg:stress-ng`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysbench`: `Ubuntu 24.04 LTS` `pkg:sysbench`; `Debian 12 (bookworm)` `pkg:sysbench`; `Rocky Linux 9.9` `extra:epel:sysbench`; `Fedora 45 Cloud` `pkg:sysbench`; `Alpine Linux 3.24.4` `pkg:sysbench`; `Ubuntu 26.04 LTS` `pkg:sysbench`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-cgtop`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `taskset`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`; `Ubuntu 26.04 LTS` `y`
- `tcpretrans-bpfcc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bpfcc-tools`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `wrk`: `Ubuntu 24.04 LTS` `pkg:wrk`; `Debian 12 (bookworm)` `pkg:wrk`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:wrk`; `Ubuntu 26.04 LTS` `pkg:wrk`

### `33-learn-cicd-iac-sre.md`

- `age-keygen`: `Ubuntu 24.04 LTS` `pkg:age`; `Debian 12 (bookworm)` `pkg:age`; `Rocky Linux 9.9` `extra:epel:age`; `Fedora 45 Cloud` `pkg:age`; `Alpine Linux 3.24.4` `pkg:age`; `Ubuntu 26.04 LTS` `pkg:age`
- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`; `Ubuntu 26.04 LTS` `pkg:prometheus-alertmanager`
- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-inventory`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-vault`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `gitlab-runner`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:gitlab-runner`; `Ubuntu 26.04 LTS` `vendor`
- `gitleaks`: `Ubuntu 24.04 LTS` `pkg:gitleaks`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:gitleaks`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:gitleaks`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `pip`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`; `Ubuntu 26.04 LTS` `pkg:python3-pip`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pytest`: `Ubuntu 24.04 LTS` `pkg:python3-pytest`; `Debian 12 (bookworm)` `pkg:python3-pytest`; `Rocky Linux 9.9` `pkg:python3-pytest`; `Fedora 45 Cloud` `pkg:python3-pytest`; `Alpine Linux 3.24.4` `pkg:py3-pytest`; `Ubuntu 26.04 LTS` `pkg:python3-pytest`
- `route`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `script`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:util-linux-script`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `service`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `sops`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:sops`; `Ubuntu 26.04 LTS` `vendor`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `vault`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `yq`: `Ubuntu 24.04 LTS` `pkg:yq`; `Debian 12 (bookworm)` `pkg:yq`; `Rocky Linux 9.9` `extra:epel:yq`; `Fedora 45 Cloud` `pkg:yq`; `Alpine Linux 3.24.4` `pkg:yq-go`; `Ubuntu 26.04 LTS` `pkg:yq`

### `35-deployment-patterns.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `firewall-cmd`: `Ubuntu 24.04 LTS` `pkg:firewalld`; `Debian 12 (bookworm)` `pkg:firewalld`; `Rocky Linux 9.9` `pkg:firewalld`; `Fedora 45 Cloud` `pkg:firewalld`; `Alpine Linux 3.24.4` `pkg:firewalld`; `Ubuntu 26.04 LTS` `pkg:firewalld`
- `httpd`: `Ubuntu 24.04 LTS` `pkg:merecat`; `Debian 12 (bookworm)` `pkg:merecat`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2`; `Ubuntu 26.04 LTS` `-`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mariadb-dump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mariadb`; `Fedora 45 Cloud` `pkg:mariadb`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `node`: `Ubuntu 24.04 LTS` `pkg:nodejs`; `Debian 12 (bookworm)` `pkg:nodejs`; `Rocky Linux 9.9` `pkg:nodejs`; `Fedora 45 Cloud` `pkg:nodejs`; `Alpine Linux 3.24.4` `pkg:nodejs`; `Ubuntu 26.04 LTS` `pkg:nodejs`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `php-fpm8.3`: `Ubuntu 24.04 LTS` `pkg:php8.3-fpm`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils-python-utils`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`

### `36-learn-cloud-aws.md`

- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`; `Ubuntu 26.04 LTS` `y`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `snap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:snapd`; `Rocky Linux 9.9` `extra:epel:snapd`; `Fedora 45 Cloud` `pkg:snapd`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swanctl`: `Ubuntu 24.04 LTS` `pkg:strongswan-swanctl`; `Debian 12 (bookworm)` `pkg:strongswan-swanctl`; `Rocky Linux 9.9` `extra:epel:strongswan`; `Fedora 45 Cloud` `pkg:strongswan`; `Alpine Linux 3.24.4` `pkg:strongswan`; `Ubuntu 26.04 LTS` `pkg:strongswan-swanctl`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`

### `37-learn-security-devsecops.md`

- `aa-status`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:apparmor-utils`; `Ubuntu 26.04 LTS` `y`
- `adduser`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `age-keygen`: `Ubuntu 24.04 LTS` `pkg:age`; `Debian 12 (bookworm)` `pkg:age`; `Rocky Linux 9.9` `extra:epel:age`; `Fedora 45 Cloud` `pkg:age`; `Alpine Linux 3.24.4` `pkg:age`; `Ubuntu 26.04 LTS` `pkg:age`
- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-vault`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-config`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `at`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`; `Ubuntu 26.04 LTS` `pkg:at`
- `atq`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`; `Ubuntu 26.04 LTS` `pkg:at`
- `atrm`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`; `Ubuntu 26.04 LTS` `pkg:at`
- `auditctl`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `augenrules`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `aureport`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `canonical-livepatch`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `capsh`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-utils`; `Ubuntu 26.04 LTS` `y`
- `chage`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `column`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `cosign`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:cosign`; `Ubuntu 26.04 LTS` `pkg:cosign`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:crowdsec`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dockerd-rootless-setuptool.sh`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:moby-engine-rootless-extras`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `dpkg-query`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `etcdctl`: `Ubuntu 24.04 LTS` `pkg:etcd-client`; `Debian 12 (bookworm)` `pkg:etcd-client`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:etcd-ctl`; `Ubuntu 26.04 LTS` `pkg:etcd-client`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `getcap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-getcap`; `Ubuntu 26.04 LTS` `y`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `gitleaks`: `Ubuntu 24.04 LTS` `pkg:gitleaks`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:gitleaks`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:gitleaks`
- `glab`: `Ubuntu 24.04 LTS` `pkg:glab`; `Debian 12 (bookworm)` `pkg:glab`; `Rocky Linux 9.9` `extra:epel:glab`; `Fedora 45 Cloud` `pkg:glab`; `Alpine Linux 3.24.4` `pkg:glab`; `Ubuntu 26.04 LTS` `pkg:glab`
- `gpasswd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `groupadd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`; `Ubuntu 26.04 LTS` `vendor`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lastlog`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:shadow-login`; `Ubuntu 26.04 LTS` `-`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`; `Ubuntu 26.04 LTS` `y`
- `lsb_release`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:lsb_release`; `Fedora 45 Cloud` `pkg:lsb_release`; `Alpine Linux 3.24.4` `pkg:lsb-release-minimal`; `Ubuntu 26.04 LTS` `y`
- `lynis`: `Ubuntu 24.04 LTS` `pkg:lynis`; `Debian 12 (bookworm)` `pkg:lynis`; `Rocky Linux 9.9` `extra:epel:lynis`; `Fedora 45 Cloud` `pkg:lynis`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:lynis`
- `needrestart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:needrestart`; `Rocky Linux 9.9` `extra:epel:needrestart`; `Fedora 45 Cloud` `pkg:needrestart`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `npm`: `Ubuntu 24.04 LTS` `pkg:npm`; `Debian 12 (bookworm)` `pkg:npm`; `Rocky Linux 9.9` `pkg:npm`; `Fedora 45 Cloud` `pkg:nodejs-npm`; `Alpine Linux 3.24.4` `pkg:npm`; `Ubuntu 26.04 LTS` `pkg:npm`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pip-audit`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `pro`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `sops`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:sops`; `Ubuntu 26.04 LTS` `vendor`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `syft`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:syft`; `Ubuntu 26.04 LTS` `vendor`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `unattended-upgrade`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `vault`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `visudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`; `Ubuntu 26.04 LTS` `pkg:wireguard-tools`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `38-learn-databases-ops.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `crontab`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:cron`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:cronie`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dropdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mysql-client-core`
- `mysqlbinlog`: `Ubuntu 24.04 LTS` `pkg:mariadb-server`; `Debian 12 (bookworm)` `pkg:mariadb-server`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb`; `Ubuntu 26.04 LTS` `pkg:mysql-server-core`
- `mysqldump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mariadb-client`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `patronictl`: `Ubuntu 24.04 LTS` `pkg:patroni`; `Debian 12 (bookworm)` `pkg:patroni`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:patroni`
- `pg_basebackup`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql-server`; `Fedora 45 Cloud` `pkg:postgresql-server`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_createcluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:postgresql-common`
- `pg_ctlcluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:postgresql-common`
- `pg_dropcluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:postgresql-common`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_dumpall`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_isready`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_lsclusters`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:postgresql-common`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_upgradecluster`: `Ubuntu 24.04 LTS` `pkg:postgresql-common`; `Debian 12 (bookworm)` `pkg:postgresql-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:postgresql-common`
- `pgbench`: `Ubuntu 24.04 LTS` `pkg:postgresql`; `Debian 12 (bookworm)` `pkg:postgresql`; `Rocky Linux 9.9` `pkg:postgresql-contrib`; `Fedora 45 Cloud` `pkg:postgresql-contrib`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql`
- `promtool`: `Ubuntu 24.04 LTS` `pkg:prometheus`; `Debian 12 (bookworm)` `pkg:prometheus`; `Rocky Linux 9.9` `extra:epel:prometheus`; `Fedora 45 Cloud` `pkg:prometheus`; `Alpine Linux 3.24.4` `pkg:prometheus`; `Ubuntu 26.04 LTS` `pkg:promtool`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pt-query-digest`: `Ubuntu 24.04 LTS` `pkg:percona-toolkit`; `Debian 12 (bookworm)` `pkg:percona-toolkit`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:percona-toolkit`
- `pt-show-grants`: `Ubuntu 24.04 LTS` `pkg:percona-toolkit`; `Debian 12 (bookworm)` `pkg:percona-toolkit`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:percona-toolkit`
- `redis-benchmark`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`; `Ubuntu 26.04 LTS` `pkg:redis-tools`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`; `Ubuntu 26.04 LTS` `pkg:redis-tools`
- `redis-server`: `Ubuntu 24.04 LTS` `pkg:redis-server`; `Debian 12 (bookworm)` `pkg:redis-server`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`; `Ubuntu 26.04 LTS` `pkg:redis-server`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `runuser`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:runuser`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vacuumdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `xtrabackup`: `Ubuntu 24.04 LTS` `pkg:percona-xtrabackup`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:percona-xtrabackup`

### `39-learn-senior-architecture.md`

- `a2dissite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `ab`: `Ubuntu 24.04 LTS` `pkg:apache2-utils`; `Debian 12 (bookworm)` `pkg:apache2-utils`; `Rocky Linux 9.9` `pkg:httpd-tools`; `Fedora 45 Cloud` `pkg:httpd-tools`; `Alpine Linux 3.24.4` `pkg:apache2-utils`; `Ubuntu 26.04 LTS` `pkg:apache2-utils`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apk`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `other`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `glab`: `Ubuntu 24.04 LTS` `pkg:glab`; `Debian 12 (bookworm)` `pkg:glab`; `Rocky Linux 9.9` `extra:epel:glab`; `Fedora 45 Cloud` `pkg:glab`; `Alpine Linux 3.24.4` `pkg:glab`; `Ubuntu 26.04 LTS` `pkg:glab`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pgbackrest`: `Ubuntu 24.04 LTS` `pkg:pgbackrest`; `Debian 12 (bookworm)` `pkg:pgbackrest`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:pgbackrest`; `Ubuntu 26.04 LTS` `pkg:pgbackrest`
- `pgbench`: `Ubuntu 24.04 LTS` `pkg:postgresql`; `Debian 12 (bookworm)` `pkg:postgresql`; `Rocky Linux 9.9` `pkg:postgresql-contrib`; `Fedora 45 Cloud` `pkg:postgresql-contrib`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `rabbitmqctl`: `Ubuntu 24.04 LTS` `pkg:rabbitmq-server`; `Debian 12 (bookworm)` `pkg:rabbitmq-server`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:rabbitmq-server`; `Alpine Linux 3.24.4` `pkg:rabbitmq-server`; `Ubuntu 26.04 LTS` `pkg:rabbitmq-server`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`; `Ubuntu 26.04 LTS` `pkg:redis-tools`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`; `Ubuntu 26.04 LTS` `pkg:restic`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:iproute-tc`; `Alpine Linux 3.24.4` `pkg:iproute2-tc`; `Ubuntu 26.04 LTS` `y`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `40-career-ladder.md`

- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `gitleaks`: `Ubuntu 24.04 LTS` `pkg:gitleaks`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:gitleaks`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:gitleaks`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`

### `41-problems-linux-systems.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-config`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `ausearch`: `Ubuntu 24.04 LTS` `pkg:auditd`; `Debian 12 (bookworm)` `pkg:auditd`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:audit`; `Ubuntu 26.04 LTS` `pkg:auditd`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `blkid`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `exportfs`: `Ubuntu 24.04 LTS` `pkg:nfs-kernel-server`; `Debian 12 (bookworm)` `pkg:nfs-kernel-server`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:nfs-utils`; `Alpine Linux 3.24.4` `pkg:nfs-utils`; `Ubuntu 26.04 LTS` `pkg:nfs-kernel-server`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `fsck.ext4`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `getenforce`: `Ubuntu 24.04 LTS` `pkg:selinux-utils`; `Debian 12 (bookworm)` `pkg:selinux-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libselinux-utils`; `Ubuntu 26.04 LTS` `pkg:selinux-utils`
- `getfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`; `Ubuntu 26.04 LTS` `pkg:acl`
- `gpg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:gpg`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gpg`; `Ubuntu 26.04 LTS` `y`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`; `Ubuntu 26.04 LTS` `y`
- `grub-install`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:grub`; `Ubuntu 26.04 LTS` `y`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `hwclock`: `Ubuntu 24.04 LTS` `pkg:util-linux-extra`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `lsinitramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `lvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `mdadm`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:mdadm`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:mdadm`; `Alpine Linux 3.24.4` `pkg:mdadm`; `Ubuntu 26.04 LTS` `y`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `needrestart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:needrestart`; `Rocky Linux 9.9` `extra:epel:needrestart`; `Fedora 45 Cloud` `pkg:needrestart`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `pkexec`: `Ubuntu 24.04 LTS` `pkg:pkexec`; `Debian 12 (bookworm)` `pkg:pkexec`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:polkit`; `Alpine Linux 3.24.4` `pkg:polkit-common`; `Ubuntu 26.04 LTS` `pkg:pkexec`
- `pvresize`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `pvs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `reboot`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `restorecon`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `run-parts`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:crontabs`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sealert`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:setroubleshoot-server`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `semanage`: `Ubuntu 24.04 LTS` `pkg:policycoreutils-python-utils`; `Debian 12 (bookworm)` `pkg:policycoreutils-python-utils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:policycoreutils-python-utils`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils-python-utils`
- `setfacl`: `Ubuntu 24.04 LTS` `pkg:acl`; `Debian 12 (bookworm)` `pkg:acl`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:acl`; `Alpine Linux 3.24.4` `pkg:acl`; `Ubuntu 26.04 LTS` `pkg:acl`
- `setsebool`: `Ubuntu 24.04 LTS` `pkg:policycoreutils`; `Debian 12 (bookworm)` `pkg:policycoreutils`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:policycoreutils`
- `sgdisk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:gdisk`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-delta`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-run`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tune2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `tuned-adm`: `Ubuntu 24.04 LTS` `pkg:tuned`; `Debian 12 (bookworm)` `pkg:tuned`; `Rocky Linux 9.9` `pkg:tuned`; `Fedora 45 Cloud` `pkg:tuned`; `Alpine Linux 3.24.4` `pkg:tuned`; `Ubuntu 26.04 LTS` `pkg:tuned`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `unattended-upgrade`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `update-grub`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:grub`; `Ubuntu 26.04 LTS` `y`
- `update-initramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `42-problems-network-dns-tls-vpn.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `at`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`; `Ubuntu 26.04 LTS` `pkg:at`
- `atq`: `Ubuntu 24.04 LTS` `pkg:at`; `Debian 12 (bookworm)` `pkg:at`; `Rocky Linux 9.9` `pkg:at`; `Fedora 45 Cloud` `pkg:at`; `Alpine Linux 3.24.4` `pkg:at`; `Ubuntu 26.04 LTS` `pkg:at`
- `certbot`: `Ubuntu 24.04 LTS` `pkg:certbot`; `Debian 12 (bookworm)` `pkg:certbot`; `Rocky Linux 9.9` `extra:epel:certbot`; `Fedora 45 Cloud` `pkg:certbot`; `Alpine Linux 3.24.4` `pkg:certbot`; `Ubuntu 26.04 LTS` `pkg:certbot`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:crowdsec`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `ifconfig`: `Ubuntu 24.04 LTS` `pkg:net-tools`; `Debian 12 (bookworm)` `pkg:net-tools`; `Rocky Linux 9.9` `pkg:net-tools`; `Fedora 45 Cloud` `pkg:net-tools`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:net-tools`
- `ifreload`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `pkg:ifupdown2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `ip6tables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `iptables-legacy`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:iptables-legacy`; `Fedora 45 Cloud` `pkg:iptables-legacy`; `Alpine Linux 3.24.4` `pkg:iptables-legacy`; `Ubuntu 26.04 LTS` `y`
- `iptables-nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `keytool`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jre-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jre-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-headless`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jre-headless`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `named-checkconf`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`; `Ubuntu 26.04 LTS` `pkg:bind9-utils`
- `named-checkzone`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `pkg:bind9-utils`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netbird`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:netbird`; `Ubuntu 26.04 LTS` `vendor`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `networkctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:systemd-networkd`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nft`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:nftables`; `Rocky Linux 9.9` `pkg:nftables`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nftables`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `rndc`: `Ubuntu 24.04 LTS` `pkg:bind9-utils`; `Debian 12 (bookworm)` `pkg:bind9-utils`; `Rocky Linux 9.9` `pkg:bind`; `Fedora 45 Cloud` `pkg:bind`; `Alpine Linux 3.24.4` `pkg:bind`; `Ubuntu 26.04 LTS` `pkg:bind9-utils`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `systemd-analyze`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tailscale`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:tailscale`; `Alpine Linux 3.24.4` `pkg:tailscale`; `Ubuntu 26.04 LTS` `vendor`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `unbound-checkconf`: `Ubuntu 24.04 LTS` `pkg:unbound`; `Debian 12 (bookworm)` `pkg:unbound`; `Rocky Linux 9.9` `pkg:unbound`; `Fedora 45 Cloud` `pkg:unbound`; `Alpine Linux 3.24.4` `pkg:unbound`; `Ubuntu 26.04 LTS` `pkg:unbound`
- `unbound-control`: `Ubuntu 24.04 LTS` `pkg:unbound`; `Debian 12 (bookworm)` `pkg:unbound`; `Rocky Linux 9.9` `pkg:unbound`; `Fedora 45 Cloud` `pkg:unbound`; `Alpine Linux 3.24.4` `pkg:unbound`; `Ubuntu 26.04 LTS` `pkg:unbound`
- `update-alternatives`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:dpkg`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`; `Ubuntu 26.04 LTS` `pkg:wireguard-tools`
- `wg-quick`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg-quick`; `Ubuntu 26.04 LTS` `pkg:wireguard-tools`

### `43-traefik-and-reverse-proxies.md`

- `a2enconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2enmod`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `a2ensite`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `caddy`: `Ubuntu 24.04 LTS` `pkg:caddy`; `Debian 12 (bookworm)` `pkg:caddy`; `Rocky Linux 9.9` `extra:epel:caddy`; `Fedora 45 Cloud` `pkg:caddy`; `Alpine Linux 3.24.4` `pkg:caddy`; `Ubuntu 26.04 LTS` `pkg:caddy`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `haproxy`: `Ubuntu 24.04 LTS` `pkg:haproxy`; `Debian 12 (bookworm)` `pkg:haproxy`; `Rocky Linux 9.9` `pkg:haproxy`; `Fedora 45 Cloud` `pkg:haproxy`; `Alpine Linux 3.24.4` `pkg:haproxy`; `Ubuntu 26.04 LTS` `pkg:haproxy`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nginx`: `Ubuntu 24.04 LTS` `pkg:nginx`; `Debian 12 (bookworm)` `pkg:nginx`; `Rocky Linux 9.9` `pkg:nginx-core`; `Fedora 45 Cloud` `pkg:nginx-core`; `Alpine Linux 3.24.4` `pkg:nginx`; `Ubuntu 26.04 LTS` `pkg:nginx`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `socat`: `Ubuntu 24.04 LTS` `pkg:socat`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:socat`; `Fedora 45 Cloud` `pkg:socat`; `Alpine Linux 3.24.4` `pkg:socat`; `Ubuntu 26.04 LTS` `pkg:socat`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `traefik`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:traefik`; `Ubuntu 26.04 LTS` `vendor`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `44-problems-docker-swarm-registry.md`

- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `docker-compose`: `Ubuntu 24.04 LTS` `pkg:docker-compose`; `Debian 12 (bookworm)` `pkg:docker-compose`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-compose-switch`; `Alpine Linux 3.24.4` `pkg:docker-cli-compose`; `Ubuntu 26.04 LTS` `-`
- `dockerd`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:moby-engine`; `Alpine Linux 3.24.4` `pkg:docker-engine`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dockerd-rootless-setuptool.sh`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:moby-engine-rootless-extras`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `loginctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:elogind`; `Ubuntu 26.04 LTS` `y`
- `lvextend`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `nano`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:nano`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:nano`; `Ubuntu 26.04 LTS` `y`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pct`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `qm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `rsync`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:rsync`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:rsync`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `tracepath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:iputils-tracepath`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iputils-tracepath`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `usermod`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`
- `vgs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lvm2`; `Rocky Linux 9.9` `pkg:lvm2`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lvm2`; `Ubuntu 26.04 LTS` `y`
- `which`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `pkg:which`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `45-dokploy-and-self-hosted-paas.md`

- `apache2ctl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apachectl`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `pkg:httpd-core`; `Fedora 45 Cloud` `pkg:httpd-core`; `Alpine Linux 3.24.4` `pkg:apache2-ctl`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `mkswap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nixpacks`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pct`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`; `Ubuntu 26.04 LTS` `pkg:restic`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sshd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `zgrep`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gzip`; `Ubuntu 26.04 LTS` `y`

### `46-problems-kubernetes.md`

- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `argocd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `arping`: `Ubuntu 24.04 LTS` `pkg:arping`; `Debian 12 (bookworm)` `pkg:arping`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:arping`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `conntrack`: `Ubuntu 24.04 LTS` `pkg:conntrack`; `Debian 12 (bookworm)` `pkg:conntrack`; `Rocky Linux 9.9` `pkg:conntrack-tools`; `Fedora 45 Cloud` `pkg:conntrack-tools`; `Alpine Linux 3.24.4` `pkg:conntrack-tools`; `Ubuntu 26.04 LTS` `pkg:conntrack`
- `containerd`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd`; `Ubuntu 26.04 LTS` `pkg:containerd`
- `crictl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:cri-tools`; `Alpine Linux 3.24.4` `pkg:cri-tools`; `Ubuntu 26.04 LTS` `vendor`
- `ctr`: `Ubuntu 24.04 LTS` `pkg:containerd`; `Debian 12 (bookworm)` `pkg:containerd`; `Rocky Linux 9.9` `extra:epel:containerd`; `Fedora 45 Cloud` `pkg:containerd`; `Alpine Linux 3.24.4` `pkg:containerd-ctr`; `Ubuntu 26.04 LTS` `pkg:containerd`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `dpkg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `etcdctl`: `Ubuntu 24.04 LTS` `pkg:etcd-client`; `Debian 12 (bookworm)` `pkg:etcd-client`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:etcd-ctl`; `Ubuntu 26.04 LTS` `pkg:etcd-client`
- `etcdutl`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:etcd-server`
- `ethtool`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `pkg:ethtool`; `Alpine Linux 3.24.4` `pkg:ethtool`; `Ubuntu 26.04 LTS` `y`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`; `Ubuntu 26.04 LTS` `vendor`
- `hostnamectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `iotop`: `Ubuntu 24.04 LTS` `pkg:iotop-c`; `Debian 12 (bookworm)` `pkg:iotop-c`; `Rocky Linux 9.9` `pkg:iotop`; `Fedora 45 Cloud` `pkg:iotop-c`; `Alpine Linux 3.24.4` `pkg:iotop`; `Ubuntu 26.04 LTS` `pkg:iotop-c`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `k3s`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:k3s`; `Ubuntu 26.04 LTS` `vendor`
- `kubeadm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubeadm`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `modprobe`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `multipath`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:multipath-tools`; `Rocky Linux 9.9` `pkg:device-mapper-multipath`; `Fedora 45 Cloud` `pkg:device-mapper-multipath`; `Alpine Linux 3.24.4` `pkg:multipath-tools`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `nslookup`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `swapoff`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `swapon`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`

### `47-cicd-gitlab-jenkins-actions-argocd.md`

- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `argocd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `buildah`: `Ubuntu 24.04 LTS` `pkg:buildah`; `Debian 12 (bookworm)` `pkg:buildah`; `Rocky Linux 9.9` `pkg:buildah`; `Fedora 45 Cloud` `pkg:buildah`; `Alpine Linux 3.24.4` `pkg:buildah`; `Ubuntu 26.04 LTS` `pkg:buildah`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `flux`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:flux`; `Ubuntu 26.04 LTS` `vendor`
- `gh`: `Ubuntu 24.04 LTS` `pkg:gh`; `Debian 12 (bookworm)` `pkg:gh`; `Rocky Linux 9.9` `extra:epel:gh`; `Fedora 45 Cloud` `pkg:gh`; `Alpine Linux 3.24.4` `pkg:github-cli`; `Ubuntu 26.04 LTS` `pkg:gh`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `gitlab-runner`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:gitlab-runner`; `Ubuntu 26.04 LTS` `vendor`
- `java`: `Ubuntu 24.04 LTS` `pkg:openjdk-21-jre-headless`; `Debian 12 (bookworm)` `pkg:openjdk-17-jre-headless`; `Rocky Linux 9.9` `pkg:java-17-openjdk-headless`; `Fedora 45 Cloud` `pkg:java-25-openjdk-headless`; `Alpine Linux 3.24.4` `pkg:openjdk21-jre-headless`; `Ubuntu 26.04 LTS` `pkg:openjdk-25-jre-headless`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `last`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:wtmpdb`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `npm`: `Ubuntu 24.04 LTS` `pkg:npm`; `Debian 12 (bookworm)` `pkg:npm`; `Rocky Linux 9.9` `pkg:npm`; `Fedora 45 Cloud` `pkg:nodejs-npm`; `Alpine Linux 3.24.4` `pkg:npm`; `Ubuntu 26.04 LTS` `pkg:npm`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `update-alternatives`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:dpkg`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `useradd`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:shadow`; `Ubuntu 26.04 LTS` `y`

### `48-wazuh-and-security-tools.md`

- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-cache`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:crowdsec`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `fail2ban-client`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `fail2ban-regex`: `Ubuntu 24.04 LTS` `pkg:fail2ban`; `Debian 12 (bookworm)` `pkg:fail2ban`; `Rocky Linux 9.9` `extra:epel:fail2ban-server`; `Fedora 45 Cloud` `pkg:fail2ban-server`; `Alpine Linux 3.24.4` `pkg:fail2ban`; `Ubuntu 26.04 LTS` `pkg:fail2ban`
- `filebeat`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `gpg`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:gpg`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:gpg`; `Ubuntu 26.04 LTS` `y`
- `iptables`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `pkg:iptables-nft`; `Fedora 45 Cloud` `pkg:iptables-nft`; `Alpine Linux 3.24.4` `pkg:iptables`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `postconf`: `Ubuntu 24.04 LTS` `pkg:postfix`; `Debian 12 (bookworm)` `pkg:postfix`; `Rocky Linux 9.9` `pkg:postfix`; `Fedora 45 Cloud` `pkg:postfix`; `Alpine Linux 3.24.4` `pkg:postfix`; `Ubuntu 26.04 LTS` `pkg:postfix`
- `postmap`: `Ubuntu 24.04 LTS` `pkg:postfix`; `Debian 12 (bookworm)` `pkg:postfix`; `Rocky Linux 9.9` `pkg:postfix`; `Fedora 45 Cloud` `pkg:postfix`; `Alpine Linux 3.24.4` `pkg:postfix`; `Ubuntu 26.04 LTS` `pkg:postfix`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `vault`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`

### `49-observability-stack-problems.md`

- `alloy`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:alloy`; `Ubuntu 26.04 LTS` `-`
- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`; `Ubuntu 26.04 LTS` `pkg:prometheus-alertmanager`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `chronyc`: `Ubuntu 24.04 LTS` `pkg:chrony`; `Debian 12 (bookworm)` `pkg:chrony`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `grafana`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `pkg:grafana`; `Fedora 45 Cloud` `pkg:grafana`; `Alpine Linux 3.24.4` `pkg:grafana`; `Ubuntu 26.04 LTS` `-`
- `helm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:helm`; `Fedora 45 Cloud` `pkg:helm`; `Alpine Linux 3.24.4` `pkg:helm`; `Ubuntu 26.04 LTS` `vendor`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `logcli`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:loki-logcli`; `Ubuntu 26.04 LTS` `vendor`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `pwgen`: `Ubuntu 24.04 LTS` `pkg:pwgen`; `Debian 12 (bookworm)` `pkg:pwgen`; `Rocky Linux 9.9` `extra:epel:pwgen`; `Fedora 45 Cloud` `pkg:pwgen`; `Alpine Linux 3.24.4` `pkg:pwgen`; `Ubuntu 26.04 LTS` `pkg:pwgen`
- `setcap`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:libcap-setcap`; `Ubuntu 26.04 LTS` `y`
- `sqlite3`: `Ubuntu 24.04 LTS` `pkg:sqlite3`; `Debian 12 (bookworm)` `pkg:sqlite3`; `Rocky Linux 9.9` `pkg:sqlite`; `Fedora 45 Cloud` `pkg:sqlite`; `Alpine Linux 3.24.4` `pkg:sqlite`; `Ubuntu 26.04 LTS` `pkg:sqlite3`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sudoedit`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `wget`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:wget`; `Fedora 45 Cloud` `pkg:wget1-wget`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `zabbix_get`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `pkg:zabbix-proxy-mysql`; `Rocky Linux 9.9` `extra:epel:zabbix`; `Fedora 45 Cloud` `pkg:zabbix`; `Alpine Linux 3.24.4` `pkg:zabbix-utils`; `Ubuntu 26.04 LTS` `pkg:zabbix-proxy-mysql`

### `50-problems-cloud-iac-proxmox.md`

- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-config`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-inventory`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-lint`: `Ubuntu 24.04 LTS` `pkg:ansible-lint`; `Debian 12 (bookworm)` `pkg:ansible-lint`; `Rocky Linux 9.9` `extra:epel:python3-ansible-lint`; `Fedora 45 Cloud` `pkg:python3-ansible-lint`; `Alpine Linux 3.24.4` `pkg:ansible-lint`; `Ubuntu 26.04 LTS` `pkg:ansible-lint`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-vault`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `apt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `bridge`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2`; `Ubuntu 26.04 LTS` `y`
- `ceph`: `Ubuntu 24.04 LTS` `pkg:ceph-common`; `Debian 12 (bookworm)` `pkg:ceph-common`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `pkg:ceph-common`; `Alpine Linux 3.24.4` `pkg:ceph18-common`; `Ubuntu 26.04 LTS` `pkg:ceph-common`
- `cloud-init`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-init`; `Ubuntu 26.04 LTS` `y`
- `corosync-cfgtool`: `Ubuntu 24.04 LTS` `pkg:corosync`; `Debian 12 (bookworm)` `pkg:corosync`; `Rocky Linux 9.9` `extra:epel:corosync`; `Fedora 45 Cloud` `pkg:corosync`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:corosync`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `growpart`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:cloud-utils-growpart`; `Ubuntu 26.04 LTS` `y`
- `ifreload`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `pkg:ifupdown2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `lsblk`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:lsblk`; `Ubuntu 26.04 LTS` `y`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `packer`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `pct`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `poweroff`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `proxmox-backup-manager`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `pvecm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `pvesubscription`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `pveum`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `pveversion`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `qm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `resize2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `terraform`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-initramfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `whois`: `Ubuntu 24.04 LTS` `pkg:whois`; `Debian 12 (bookworm)` `pkg:whois`; `Rocky Linux 9.9` `pkg:whois`; `Fedora 45 Cloud` `pkg:whois`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `pkg:whois`
- `zfs`: `Ubuntu 24.04 LTS` `pkg:zfs-fuse`; `Debian 12 (bookworm)` `pkg:zfs-fuse`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:zfs`; `Ubuntu 26.04 LTS` `pkg:zfs-fuse`

### `51-problems-databases-storage-backup.md`

- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `borg`: `Ubuntu 24.04 LTS` `pkg:borgbackup`; `Debian 12 (bookworm)` `pkg:borgbackup`; `Rocky Linux 9.9` `extra:epel:borgbackup`; `Fedora 45 Cloud` `pkg:borgbackup`; `Alpine Linux 3.24.4` `pkg:borgbackup`; `Ubuntu 26.04 LTS` `pkg:borgbackup`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `findmnt`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:findmnt`; `Ubuntu 26.04 LTS` `y`
- `flyway`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `liquibase`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `mc`: `Ubuntu 24.04 LTS` `pkg:mc`; `Debian 12 (bookworm)` `pkg:mc`; `Rocky Linux 9.9` `pkg:mc`; `Fedora 45 Cloud` `pkg:mc`; `Alpine Linux 3.24.4` `pkg:mc`; `Ubuntu 26.04 LTS` `pkg:mc`
- `mongosh`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `mysql`: `Ubuntu 24.04 LTS` `pkg:mariadb-client-core`; `Debian 12 (bookworm)` `pkg:mariadb-client-core`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mysql-client-core`
- `mysqldump`: `Ubuntu 24.04 LTS` `pkg:mariadb-client`; `Debian 12 (bookworm)` `pkg:mariadb-client`; `Rocky Linux 9.9` `pkg:mysql`; `Fedora 45 Cloud` `pkg:mysql`; `Alpine Linux 3.24.4` `pkg:mariadb-client`; `Ubuntu 26.04 LTS` `pkg:mariadb-client`
- `nc`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:netcat-openbsd`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_dumpall`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_isready`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pgbackrest`: `Ubuntu 24.04 LTS` `pkg:pgbackrest`; `Debian 12 (bookworm)` `pkg:pgbackrest`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:pgbackrest`; `Ubuntu 26.04 LTS` `pkg:pgbackrest`
- `proxmox-backup-manager`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `qm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `rclone`: `Ubuntu 24.04 LTS` `pkg:rclone`; `Debian 12 (bookworm)` `pkg:rclone`; `Rocky Linux 9.9` `extra:epel:rclone`; `Fedora 45 Cloud` `pkg:rclone`; `Alpine Linux 3.24.4` `pkg:rclone`; `Ubuntu 26.04 LTS` `pkg:rclone`
- `redis-cli`: `Ubuntu 24.04 LTS` `pkg:redis-tools`; `Debian 12 (bookworm)` `pkg:redis-tools`; `Rocky Linux 9.9` `pkg:redis`; `Fedora 45 Cloud` `pkg:valkey-compat-redis`; `Alpine Linux 3.24.4` `pkg:redis`; `Ubuntu 26.04 LTS` `pkg:redis-tools`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`; `Ubuntu 26.04 LTS` `pkg:restic`
- `smartctl`: `Ubuntu 24.04 LTS` `pkg:smartmontools`; `Debian 12 (bookworm)` `pkg:smartmontools`; `Rocky Linux 9.9` `pkg:smartmontools`; `Fedora 45 Cloud` `pkg:smartmontools`; `Alpine Linux 3.24.4` `pkg:smartmontools`; `Ubuntu 26.04 LTS` `pkg:smartmontools`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `sysctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `vacuumdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `velero`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `zfs`: `Ubuntu 24.04 LTS` `pkg:zfs-fuse`; `Debian 12 (bookworm)` `pkg:zfs-fuse`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:zfs`; `Ubuntu 26.04 LTS` `pkg:zfs-fuse`

### `52-devops-day-to-day.md`

- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`; `Ubuntu 26.04 LTS` `pkg:prometheus-alertmanager`
- `ansible`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `ansible-playbook`: `Ubuntu 24.04 LTS` `pkg:ansible-core`; `Debian 12 (bookworm)` `pkg:ansible-core`; `Rocky Linux 9.9` `pkg:ansible-core`; `Fedora 45 Cloud` `pkg:ansible-core`; `Alpine Linux 3.24.4` `pkg:ansible-core`; `Ubuntu 26.04 LTS` `pkg:ansible-core`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `aws`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `pkg:awscli`; `Rocky Linux 9.9` `pkg:awscli2`; `Fedora 45 Cloud` `pkg:awscli2`; `Alpine Linux 3.24.4` `pkg:aws-cli`; `Ubuntu 26.04 LTS` `pkg:awscli`
- `createdb`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `dig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:bind9-dnsutils`; `Rocky Linux 9.9` `pkg:bind-utils`; `Fedora 45 Cloud` `pkg:bind-utils`; `Alpine Linux 3.24.4` `pkg:bind-tools`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `git`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:git`; `Rocky Linux 9.9` `pkg:git-core`; `Fedora 45 Cloud` `pkg:git-core`; `Alpine Linux 3.24.4` `pkg:git`; `Ubuntu 26.04 LTS` `y`
- `gitlab-runner`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:gitlab-runner`; `Ubuntu 26.04 LTS` `vendor`
- `iostat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `journalctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `k6`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `lsof`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:lsof`; `Rocky Linux 9.9` `pkg:lsof`; `Fedora 45 Cloud` `pkg:lsof`; `Alpine Linux 3.24.4` `bb`; `Ubuntu 26.04 LTS` `y`
- `mc`: `Ubuntu 24.04 LTS` `pkg:mc`; `Debian 12 (bookworm)` `pkg:mc`; `Rocky Linux 9.9` `pkg:mc`; `Fedora 45 Cloud` `pkg:mc`; `Alpine Linux 3.24.4` `pkg:mc`; `Ubuntu 26.04 LTS` `pkg:mc`
- `namei`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:util-linux-misc`; `Ubuntu 26.04 LTS` `y`
- `netplan`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `extra:epel:netplan`; `Fedora 45 Cloud` `pkg:netplan`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`
- `pg_restore`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `pidstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:sysstat`; `Rocky Linux 9.9` `pkg:sysstat`; `Fedora 45 Cloud` `pkg:sysstat`; `Alpine Linux 3.24.4` `pkg:sysstat`; `Ubuntu 26.04 LTS` `y`
- `psql`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `resolvectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:systemd-resolved`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `tcpdump`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `pkg:tcpdump`; `Fedora 45 Cloud` `pkg:tcpdump`; `Alpine Linux 3.24.4` `pkg:tcpdump`; `Ubuntu 26.04 LTS` `y`
- `timedatectl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `trivy`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:trivy`; `Fedora 45 Cloud` `pkg:trivy`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `update-ca-certificates`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:ca-certificates`; `Ubuntu 26.04 LTS` `y`
- `vmstat`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:procps-ng`; `Ubuntu 26.04 LTS` `y`

### `53-oss-devops-toolbox.md`

- `amtool`: `Ubuntu 24.04 LTS` `pkg:prometheus-alertmanager`; `Debian 12 (bookworm)` `pkg:prometheus-alertmanager`; `Rocky Linux 9.9` `extra:epel:alertmanager`; `Fedora 45 Cloud` `pkg:alertmanager`; `Alpine Linux 3.24.4` `pkg:alertmanager`; `Ubuntu 26.04 LTS` `pkg:prometheus-alertmanager`
- `apt-get`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `apt-mark`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `other`; `Fedora 45 Cloud` `other`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `y`
- `argocd`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `bao`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:openbao`; `Fedora 45 Cloud` `pkg:openbao`; `Alpine Linux 3.24.4` `pkg:openbao`; `Ubuntu 26.04 LTS` `vendor`
- `bash`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:bash`; `Ubuntu 26.04 LTS` `y`
- `cscli`: `Ubuntu 24.04 LTS` `pkg:crowdsec`; `Debian 12 (bookworm)` `pkg:crowdsec`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `pkg:crowdsec`
- `curl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:curl`; `Ubuntu 26.04 LTS` `y`
- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `jq`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:jq`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:jq`; `Ubuntu 26.04 LTS` `y`
- `k3s`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:k3s`; `Ubuntu 26.04 LTS` `vendor`
- `kubectl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:kubectl`; `Ubuntu 26.04 LTS` `vendor`
- `nmap`: `Ubuntu 24.04 LTS` `pkg:nmap`; `Debian 12 (bookworm)` `pkg:nmap`; `Rocky Linux 9.9` `pkg:nmap`; `Fedora 45 Cloud` `pkg:nmap`; `Alpine Linux 3.24.4` `pkg:nmap`; `Ubuntu 26.04 LTS` `pkg:nmap`
- `pg_dump`: `Ubuntu 24.04 LTS` `pkg:postgresql-client`; `Debian 12 (bookworm)` `pkg:postgresql-client`; `Rocky Linux 9.9` `pkg:postgresql`; `Fedora 45 Cloud` `pkg:postgresql`; `Alpine Linux 3.24.4` `pkg:postgresql16-client`; `Ubuntu 26.04 LTS` `pkg:postgresql-client`
- `python3`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:python3`; `Ubuntu 26.04 LTS` `y`
- `restic`: `Ubuntu 24.04 LTS` `pkg:restic`; `Debian 12 (bookworm)` `pkg:restic`; `Rocky Linux 9.9` `extra:epel:restic`; `Fedora 45 Cloud` `pkg:restic`; `Alpine Linux 3.24.4` `pkg:restic`; `Ubuntu 26.04 LTS` `pkg:restic`
- `ss`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:iproute2-ss`; `Ubuntu 26.04 LTS` `y`
- `sudo`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:sudo`; `Ubuntu 26.04 LTS` `y`
- `systemctl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `ufw`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:ufw`; `Rocky Linux 9.9` `extra:epel:ufw`; `Fedora 45 Cloud` `pkg:ufw`; `Alpine Linux 3.24.4` `pkg:ufw`; `Ubuntu 26.04 LTS` `y`
- `wg`: `Ubuntu 24.04 LTS` `pkg:wireguard-tools`; `Debian 12 (bookworm)` `pkg:wireguard-tools`; `Rocky Linux 9.9` `pkg:wireguard-tools`; `Fedora 45 Cloud` `pkg:wireguard-tools`; `Alpine Linux 3.24.4` `pkg:wireguard-tools-wg`; `Ubuntu 26.04 LTS` `pkg:wireguard-tools`

### `54-practice-arena.md`

- `docker`: `Ubuntu 24.04 LTS` `pkg:docker.io`; `Debian 12 (bookworm)` `pkg:docker.io`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `pkg:docker-cli`; `Alpine Linux 3.24.4` `pkg:docker-cli`; `Ubuntu 26.04 LTS` `pkg:docker.io`
- `openssl`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:openssl`; `Ubuntu 26.04 LTS` `y`

## Not on every system, used by no module

- `a2disconf`: `Ubuntu 24.04 LTS` `pkg:apache2`; `Debian 12 (bookworm)` `pkg:apache2`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `pkg:apache2`
- `age`: `Ubuntu 24.04 LTS` `pkg:age`; `Debian 12 (bookworm)` `pkg:age`; `Rocky Linux 9.9` `extra:epel:age`; `Fedora 45 Cloud` `pkg:age`; `Alpine Linux 3.24.4` `pkg:age`; `Ubuntu 26.04 LTS` `pkg:age`
- `apropos`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:man-db`; `Ubuntu 26.04 LTS` `y`
- `cilium`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `dumpe2fs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `e2fsck`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `y`; `Ubuntu 26.04 LTS` `y`
- `grub-mkconfig`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `root`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:grub`; `Ubuntu 26.04 LTS` `y`
- `grub2-mkconfig`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `gunicorn`: `Ubuntu 24.04 LTS` `pkg:gunicorn`; `Debian 12 (bookworm)` `pkg:gunicorn`; `Rocky Linux 9.9` `extra:epel:python3-gunicorn`; `Fedora 45 Cloud` `pkg:python3-gunicorn`; `Alpine Linux 3.24.4` `pkg:py3-gunicorn`; `Ubuntu 26.04 LTS` `pkg:gunicorn`
- `mcelog`: `Ubuntu 24.04 LTS` `-`; `Debian 12 (bookworm)` `-`; `Rocky Linux 9.9` `pkg:mcelog`; `Fedora 45 Cloud` `pkg:mcelog`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `-`
- `mkfs.xfs`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `pkg:xfsprogs`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `pkg:xfsprogs`; `Ubuntu 26.04 LTS` `y`
- `ncat`: `Ubuntu 24.04 LTS` `pkg:ncat`; `Debian 12 (bookworm)` `pkg:ncat`; `Rocky Linux 9.9` `pkg:nmap-ncat`; `Fedora 45 Cloud` `pkg:nmap-ncat`; `Alpine Linux 3.24.4` `pkg:nmap-ncat`; `Ubuntu 26.04 LTS` `pkg:ncat`
- `nerdctl`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `pkg:nerdctl`; `Ubuntu 26.04 LTS` `vendor`
- `pip3`: `Ubuntu 24.04 LTS` `pkg:python3-pip`; `Debian 12 (bookworm)` `pkg:python3-pip`; `Rocky Linux 9.9` `pkg:python3-pip`; `Fedora 45 Cloud` `pkg:python3-pip`; `Alpine Linux 3.24.4` `pkg:py3-pip`; `Ubuntu 26.04 LTS` `pkg:python3-pip`
- `pvesm`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `vendor`; `Fedora 45 Cloud` `vendor`; `Alpine Linux 3.24.4` `vendor`; `Ubuntu 26.04 LTS` `vendor`
- `readarray`: `Ubuntu 24.04 LTS` `sh`; `Debian 12 (bookworm)` `sh`; `Rocky Linux 9.9` `sh`; `Fedora 45 Cloud` `sh`; `Alpine Linux 3.24.4` `bash`; `Ubuntu 26.04 LTS` `sh`
- `screen`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `extra:epel:screen`; `Fedora 45 Cloud` `pkg:screen`; `Alpine Linux 3.24.4` `pkg:screen`; `Ubuntu 26.04 LTS` `y`
- `tofu`: `Ubuntu 24.04 LTS` `vendor`; `Debian 12 (bookworm)` `vendor`; `Rocky Linux 9.9` `extra:epel:opentofu`; `Fedora 45 Cloud` `pkg:opentofu`; `Alpine Linux 3.24.4` `pkg:opentofu`; `Ubuntu 26.04 LTS` `vendor`
- `unattended-upgrades`: `Ubuntu 24.04 LTS` `y`; `Debian 12 (bookworm)` `y`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `-`; `Ubuntu 26.04 LTS` `y`
- `yamllint`: `Ubuntu 24.04 LTS` `pkg:yamllint`; `Debian 12 (bookworm)` `pkg:yamllint`; `Rocky Linux 9.9` `extra:epel:yamllint`; `Fedora 45 Cloud` `pkg:yamllint`; `Alpine Linux 3.24.4` `pkg:yamllint`; `Ubuntu 26.04 LTS` `pkg:yamllint`
- `yum`: `Ubuntu 24.04 LTS` `other`; `Debian 12 (bookworm)` `other`; `Rocky Linux 9.9` `y`; `Fedora 45 Cloud` `y`; `Alpine Linux 3.24.4` `other`; `Ubuntu 26.04 LTS` `other`
- `zpool`: `Ubuntu 24.04 LTS` `pkg:zfs-fuse`; `Debian 12 (bookworm)` `pkg:zfs-fuse`; `Rocky Linux 9.9` `-`; `Fedora 45 Cloud` `-`; `Alpine Linux 3.24.4` `pkg:zfs`; `Ubuntu 26.04 LTS` `pkg:zfs-fuse`

## Overrides applied

| Name | System | Status | Reason |
| --- | --- | --- | --- |
| apt | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-cache | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-cache | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-cache | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-config | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-config | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-config | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-get | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-get | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-get | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-key | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-key | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-key | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-mark | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-mark | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| apt-mark | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg-query | rocky-9 | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg-query | fedora | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dpkg-query | alpine | other | Debian/Ubuntu's package tools; this family installs software with its own manager |
| dnf | ubuntu-24.04 | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| dnf | debian-12 | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| dnf | alpine | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| dnf | ubuntu-26.04 | other | the RHEL/Fedora package manager; Debian, Ubuntu and Alpine use their own |
| yum | ubuntu-24.04 | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| yum | debian-12 | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| yum | alpine | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| yum | ubuntu-26.04 | other | the older RHEL-family package manager; Debian, Ubuntu and Alpine use their own |
| rpm | ubuntu-24.04 | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| rpm | debian-12 | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| rpm | alpine | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| rpm | ubuntu-26.04 | other | the RHEL-family package tool; packaged elsewhere for building or reading RPMs, not to install |
| apk | ubuntu-24.04 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | debian-12 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | rocky-9 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | fedora | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| apk | ubuntu-26.04 | other | Alpine's package manager; the apk-tools package elsewhere is not how that system installs software |
| docker | rocky-9 | vendor | only podman-docker (a podman shim) ships /usr/bin/docker; Docker CE comes from Docker's repository |
| docker-compose | rocky-9 | vendor | not in Rocky's repositories; Docker CE comes from Docker's own repository |
| dockerd | rocky-9 | vendor | not in Rocky's repositories; Docker CE comes from Docker's own repository |
| vault | rocky-9 | vendor | only openbao-vault-compat (OpenBao's vault shim) ships vault; Vault comes from HashiCorp |
| vault | fedora | vendor | only openbao-vault-compat (OpenBao's vault shim) ships vault; Vault comes from HashiCorp |
| tofu | ubuntu-24.04 | vendor | python3-ufo-tofu ships an unrelated /usr/bin/tofu; OpenTofu comes from its own repository |
| tofu | ubuntu-26.04 | vendor | python3-ufo-tofu ships an unrelated /usr/bin/tofu; OpenTofu comes from its own repository |
| kubectl | debian-12 | vendor | kubernetes-client is kubectl 1.20 (2021); a current kubectl comes from pkgs.k8s.io |
| kubectl | fedora | vendor | one package per Kubernetes minor (kubernetes1.33-client to 1.37); match the cluster: pkgs.k8s.io |
| kubeadm | fedora | vendor | one package per Kubernetes minor (kubernetes1.33-kubeadm to 1.37); match the cluster: pkgs.k8s.io |
| packer | debian-12 | vendor | Debian's packer is 1.6.6 (2020); a current Packer comes from HashiCorp's repository |
| java | alpine | pkg:openjdk21-jre-headless | java-common only manages the java link (depends on /bin/sh alone); openjdk21-jre-headless brings a JRE |
| createdb | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| createdb | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| createdb | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| dropdb | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| dropdb | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| dropdb | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| pg_basebackup | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_basebackup | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_basebackup | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| pg_dump | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_dump | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_dump | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| pg_dumpall | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_dumpall | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_dumpall | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| pg_isready | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_isready | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_isready | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| pg_restore | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| pg_restore | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| pg_restore | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| pgbench | debian-12 | pkg:postgresql | postgresql-client-common only links it to pg_wrapper; the program is in postgresql-15 (via postgresql) |
| pgbench | ubuntu-24.04 | pkg:postgresql | postgresql-client-common only links it to pg_wrapper; the program is in postgresql-16 (via postgresql) |
| pgbench | ubuntu-26.04 | pkg:postgresql | postgresql-client-common only links it to pg_wrapper; the program is in postgresql-18 (via postgresql) |
| psql | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| psql | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| psql | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| vacuumdb | debian-12 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-15 |
| vacuumdb | ubuntu-24.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-16 |
| vacuumdb | ubuntu-26.04 | pkg:postgresql-client | postgresql-client-common only links it to pg_wrapper; postgresql-client brings postgresql-client-18 |
| iotop | debian-12 | pkg:iotop-c | ships /usr/sbin/iotop-c; its postinst links /usr/sbin/iotop with update-alternatives |
| iotop | ubuntu-24.04 | pkg:iotop-c | ships /usr/sbin/iotop-c; its postinst links /usr/sbin/iotop with update-alternatives |
| iotop | ubuntu-26.04 | pkg:iotop-c | ships /usr/sbin/iotop-c; its postinst links /usr/sbin/iotop with update-alternatives |
| java | debian-12 | pkg:openjdk-17-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/java with update-alternatives |
| java | ubuntu-24.04 | pkg:openjdk-21-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/java with update-alternatives |
| java | ubuntu-26.04 | pkg:openjdk-25-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/java with update-alternatives |
| jcmd | debian-12 | pkg:openjdk-17-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jcmd with update-alternatives |
| jcmd | ubuntu-24.04 | pkg:openjdk-21-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jcmd with update-alternatives |
| jcmd | ubuntu-26.04 | pkg:openjdk-25-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jcmd with update-alternatives |
| jstack | debian-12 | pkg:openjdk-17-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstack with update-alternatives |
| jstack | ubuntu-24.04 | pkg:openjdk-21-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstack with update-alternatives |
| jstack | ubuntu-26.04 | pkg:openjdk-25-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstack with update-alternatives |
| jstat | debian-12 | pkg:openjdk-17-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstat with update-alternatives |
| jstat | ubuntu-24.04 | pkg:openjdk-21-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstat with update-alternatives |
| jstat | ubuntu-26.04 | pkg:openjdk-25-jdk-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/jstat with update-alternatives |
| keytool | debian-12 | pkg:openjdk-17-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/keytool with update-alternatives |
| keytool | ubuntu-24.04 | pkg:openjdk-21-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/keytool with update-alternatives |
| keytool | ubuntu-26.04 | pkg:openjdk-25-jre-headless | ships it in /usr/lib/jvm; its postinst links /usr/bin/keytool with update-alternatives |
| nc | debian-12 | pkg:netcat-openbsd | ships /bin/nc.openbsd; its postinst links /bin/nc with update-alternatives |
| php | debian-12 | pkg:php8.2-cli | ships /usr/bin/php8.2; its postinst links /usr/bin/php with update-alternatives |
| php | ubuntu-24.04 | pkg:php8.3-cli | ships /usr/bin/php8.3; its postinst links /usr/bin/php with update-alternatives |
| php | ubuntu-26.04 | pkg:php8.5-cli | php-cli depends on it; its postinst links /usr/bin/php with update-alternatives |
| sar | debian-12 | pkg:sysstat | ships /usr/bin/sar.sysstat; its postinst links /usr/bin/sar with update-alternatives |
| telnet | debian-12 | pkg:inetutils-telnet | ships /usr/bin/inetutils-telnet; its postinst links /usr/bin/telnet with update-alternatives |
| traceroute | ubuntu-24.04 | pkg:traceroute | ships /usr/bin/traceroute.db; its postinst links /usr/bin/traceroute with update-alternatives |
| traceroute | ubuntu-26.04 | pkg:traceroute | ships /usr/bin/traceroute.db; its postinst links /usr/bin/traceroute with update-alternatives |
| argocd | ubuntu-24.04 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | debian-12 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | rocky-9 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | fedora | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | alpine | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| argocd | ubuntu-26.04 | vendor | in no system's repositories; Argo CD's CLI comes from the project's GitHub releases |
| aws | ubuntu-24.04 | vendor | not packaged here; AWS CLI v2 comes from AWS's own installer |
| bao | ubuntu-24.04 | vendor | not packaged here; OpenBao comes from the project's own packages |
| bao | ubuntu-26.04 | vendor | not packaged here; OpenBao comes from the project's own packages |
| bao | debian-12 | vendor | not packaged here; OpenBao comes from the project's own packages |
| cilium | ubuntu-24.04 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | debian-12 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | rocky-9 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | fedora | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | alpine | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cilium | ubuntu-26.04 | vendor | in no system's repositories; the Cilium CLI comes from the project's GitHub releases |
| cosign | ubuntu-24.04 | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| cosign | debian-12 | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| cosign | rocky-9 | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| cosign | fedora | vendor | not packaged here; cosign comes from Sigstore's own release packages |
| crictl | ubuntu-24.04 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| crictl | ubuntu-26.04 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| crictl | debian-12 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| crictl | rocky-9 | vendor | not packaged here; crictl (cri-tools) comes from the Kubernetes project's repository (pkgs.k8s.io) |
| cscli | rocky-9 | vendor | not packaged here; CrowdSec (cscli) comes from CrowdSec's own repository |
| cscli | fedora | vendor | not packaged here; CrowdSec (cscli) comes from CrowdSec's own repository |
| cscli | alpine | vendor | not packaged here; CrowdSec (cscli) comes from CrowdSec's own repository |
| filebeat | ubuntu-24.04 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | debian-12 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | rocky-9 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | fedora | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | alpine | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| filebeat | ubuntu-26.04 | vendor | in no system's repositories; Filebeat comes from Elastic's own repository |
| flux | ubuntu-24.04 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | ubuntu-26.04 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | debian-12 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | rocky-9 | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| flux | fedora | vendor | not packaged here; the Flux CLI comes from the Flux project's installer or GitHub releases |
| gitlab-runner | ubuntu-24.04 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | ubuntu-26.04 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | debian-12 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | rocky-9 | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitlab-runner | fedora | vendor | not packaged here; GitLab Runner comes from GitLab's own repository |
| gitleaks | debian-12 | vendor | not packaged here; gitleaks comes from the project's GitHub releases |
| gitleaks | rocky-9 | vendor | not packaged here; gitleaks comes from the project's GitHub releases |
| gitleaks | alpine | vendor | not packaged here; gitleaks comes from the project's GitHub releases |
| helm | ubuntu-24.04 | vendor | not packaged here; Helm comes from the Helm project's installer or repository |
| helm | ubuntu-26.04 | vendor | not packaged here; Helm comes from the Helm project's installer or repository |
| helm | debian-12 | vendor | not packaged here; Helm comes from the Helm project's installer or repository |
| k3s | ubuntu-24.04 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | ubuntu-26.04 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | debian-12 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | rocky-9 | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k3s | fedora | vendor | not packaged here; k3s is installed with the project's own installer (get.k3s.io) |
| k6 | ubuntu-24.04 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | debian-12 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | rocky-9 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | fedora | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | alpine | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| k6 | ubuntu-26.04 | vendor | in no system's repositories; k6 comes from Grafana's own repository |
| kubeadm | ubuntu-24.04 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubeadm | ubuntu-26.04 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubeadm | debian-12 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubeadm | rocky-9 | vendor | not packaged here; kubeadm comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubectl | ubuntu-24.04 | vendor | not packaged here; kubectl comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubectl | ubuntu-26.04 | vendor | not packaged here; kubectl comes from the Kubernetes project's repository (pkgs.k8s.io) |
| kubectl | rocky-9 | vendor | not packaged here; kubectl comes from the Kubernetes project's repository (pkgs.k8s.io) |
| logcli | ubuntu-24.04 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | ubuntu-26.04 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | debian-12 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | rocky-9 | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| logcli | fedora | vendor | not packaged here; logcli comes with Grafana Loki's own releases |
| mongosh | ubuntu-24.04 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | debian-12 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | rocky-9 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | fedora | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | alpine | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| mongosh | ubuntu-26.04 | vendor | in no system's repositories; mongosh comes from MongoDB's own repository |
| nerdctl | ubuntu-24.04 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | ubuntu-26.04 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | debian-12 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | rocky-9 | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| nerdctl | fedora | vendor | not packaged here; nerdctl comes from the containerd project's GitHub releases |
| netbird | ubuntu-24.04 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | ubuntu-26.04 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | debian-12 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | rocky-9 | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| netbird | fedora | vendor | not packaged here; NetBird comes from its vendor's own repository or installer |
| packer | ubuntu-24.04 | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| packer | ubuntu-26.04 | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| packer | fedora | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| packer | alpine | vendor | not packaged here; Packer comes from HashiCorp's own repository |
| pct | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pct | ubuntu-26.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| proxmox-backup-manager | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | debian-12 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | rocky-9 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | fedora | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | alpine | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| proxmox-backup-manager | ubuntu-26.04 | vendor | in no system's repositories; part of Proxmox Backup Server, installed from Proxmox's own repository |
| pvecm | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvecm | ubuntu-26.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pvesm | ubuntu-26.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| pveversion | ubuntu-26.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| py-spy | ubuntu-24.04 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | debian-12 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | rocky-9 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | fedora | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | alpine | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| py-spy | ubuntu-26.04 | vendor | in no system's repositories; py-spy is installed with pip from PyPI |
| qm | ubuntu-24.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | debian-12 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | rocky-9 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | fedora | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | alpine | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| qm | ubuntu-26.04 | vendor | in no system's repositories; part of Proxmox VE, installed from Proxmox's own repository |
| sops | ubuntu-24.04 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | ubuntu-26.04 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | debian-12 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | rocky-9 | vendor | not packaged here; sops comes from the project's GitHub releases |
| sops | fedora | vendor | not packaged here; sops comes from the project's GitHub releases |
| syft | ubuntu-24.04 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | ubuntu-26.04 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | debian-12 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | rocky-9 | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| syft | fedora | vendor | not packaged here; Syft comes from Anchore's own installer or releases |
| tailscale | ubuntu-24.04 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| tailscale | ubuntu-26.04 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| tailscale | debian-12 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| tailscale | rocky-9 | vendor | not packaged here; Tailscale comes from Tailscale's own repository |
| terraform | ubuntu-24.04 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | debian-12 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | rocky-9 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | fedora | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | alpine | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| terraform | ubuntu-26.04 | vendor | in no system's repositories; Terraform comes from HashiCorp's own repository |
| tofu | debian-12 | vendor | not packaged here; OpenTofu comes from its own repository or installer |
| traefik | ubuntu-24.04 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | ubuntu-26.04 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | debian-12 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | rocky-9 | vendor | not packaged here; Traefik comes from the project's releases or container image |
| traefik | fedora | vendor | not packaged here; Traefik comes from the project's releases or container image |
| trivy | ubuntu-24.04 | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| trivy | ubuntu-26.04 | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| trivy | debian-12 | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| trivy | alpine | vendor | not packaged here; Trivy comes from Aqua Security's own repository |
| vault | ubuntu-24.04 | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| vault | ubuntu-26.04 | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| vault | debian-12 | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| vault | alpine | vendor | not packaged here; Vault comes from HashiCorp's own repository |
| velero | ubuntu-24.04 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | debian-12 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | rocky-9 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | fedora | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | alpine | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |
| velero | ubuntu-26.04 | vendor | in no system's repositories; Velero's CLI comes from the project's GitHub releases |

## Skipped words

- `/usr/share/gitlab-runner/clear-docker-cache`: not a plain name
- `/var/ossec/bin/agent_control`: not a plain name
- `/var/ossec/bin/wazuh-logtest`: not a plain name

## Excluded cards

- `Enter-PSSession / Invoke-Command`
- `Get-CimInstance`
- `Get-Counter`
- `Get-HotFix / wusa / Get-WindowsUpdateLog`
- `Get-IISSite / Get-WebBinding`
- `Get-NetAdapter / netsh wlan`
- `Get-NetTCPConnection`
- `Get-Process`
- `Get-Service / sc.exe`
- `Get-Volume / Get-ChildItem`
- `Get-WinEvent`
- `New-NetFirewallRule / Get-NetFirewallRule`
- `Resolve-DnsName / Clear-DnsClientCache`
- `Select-Object / Where-Object / Sort-Object`
- `Start-Job / Get-Job`
- `Test-NetConnection`
- `bcdedit / msconfig`
- `brew / softwareupdate / pkgutil / xcode-select`
- `chkdsk`
- `curl.exe`
- `diskutil`
- `findstr / Get-Content`
- `fs_usage / mdutil`
- `ipconfig`
- `launchctl`
- `log show / log stream`
- `logman`
- `mstsc / qwinsta / rwinsta`
- `net`
- `netsh http`
- `netsh int`
- `nettop`
- `networkQuality / wdutil`
- `networksetup / ipconfig getifaddr`
- `nltest / w32tm`
- `open`
- `pathping / tracert`
- `pmset`
- `sample / spindump`
- `schtasks / Get-ScheduledTask`
- `scutil --dns / dscacheutil`
- `spctl / xattr`
- `sw_vers / system_profiler`
- `tasklist / taskkill`
- `tmutil`
- `vm_stat / memory_pressure`
- `vmware-toolbox-cmd`

## This run

- Probed: `ubuntu-24.04`, `debian-12`, `rocky-9`, `fedora`, `alpine`, `ubuntu-26.04`
- Kept from an earlier run: none
- Run time: 4 min 14 s
